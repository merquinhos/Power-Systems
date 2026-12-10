"""Análise completa da Letra C: capacidade máxima, carregamento normativo e perdas das linhas."""

from pathlib import Path
import re
import matplotlib.pyplot as plt
import numpy as np


BASE_DIR = Path(__file__).resolve().parent.parent
PASTA_C = Path(__file__).resolve().parent
SAIDA_FIG = PASTA_C / "figuras"
SAIDA_FIG.mkdir(parents=True, exist_ok=True)


def ler_pwf_dlin(caminho_pwf: Path) -> tuple[float, list[dict]]:
    """Lê Sbase e parâmetros elétricos/capacidades do bloco DLIN."""
    linhas = caminho_pwf.read_text(encoding="latin-1").splitlines()
    bloco = None
    sbase = 100.0
    ramos = []
    for l in linhas:
        tag = l[:4].strip()
        if tag in {"DCTE", "DBAR", "DLIN", "DGER", "DGLT", "DARE", "DGBT", "FIM"}:
            bloco = tag
            continue
        if l.startswith("99999"):
            bloco = None
            continue
        if not l.strip() or l.lstrip().startswith("("):
            continue
        if bloco == "DCTE" and "BASE" in l:
            p = l.split()
            for i, tok in enumerate(p[:-1]):
                if tok == "BASE":
                    sbase = float(p[i + 1])
        elif bloco == "DLIN":
            de = int(l[0:5])
            pa = int(l[10:15])
            r_pu = float(l[20:26].strip() or 0.0) / 100.0
            x_pu = float(l[26:32].strip() or 0.0) / 100.0
            b_pu = float(l[32:38].strip() or 0.0) / sbase
            tap = float(l[38:43].strip() or 1.0)
            cn = float(l[64:68].strip() or 0.0)
            ce = float(l[68:72].strip() or 0.0)
            eh_trafo = (de, pa) in {(1, 3), (2, 4)}
            ramos.append({
                "de": de,
                "pa": pa,
                "tipo": "Trafo" if eh_trafo else "LT",
                "r_pu": r_pu,
                "x_pu": x_pu,
                "b_pu": b_pu,
                "tap": tap,
                "cn": cn,
                "ce": ce,
            })
    return sbase, ramos


def ler_rlin_base(caminho_rel: Path) -> dict:
    """Lê tensões das barras, fluxos, carregamentos (%) e perdas do RLIN_base.rel."""
    linhas = caminho_rel.read_text(encoding="latin-1").splitlines()
    v_pu: dict[int, float] = {}
    fluxos: dict[tuple[int, int], dict] = {}
    em_completo = False
    barra_atual = None
    tot_ger_p = tot_car_p = tot_perda_p = tot_perda_q = 0.0

    for idx, l in enumerate(linhas):
        if "RELATORIO COMPLETO DO SISTEMA" in l:
            em_completo = True
            continue
        if "TOTAIS DA AREA" in l:
            em_completo = False
            for j in range(idx + 1, min(idx + 12, len(linhas))):
                nums = re.findall(r"-?\d+\.\d+", linhas[j])
                if len(nums) >= 8 and tot_ger_p == 0.0:
                    tot_ger_p = float(nums[0])
                    tot_car_p = float(nums[2])
                    tot_perda_p = float(nums[7])
                elif len(nums) >= 8 and tot_ger_p != 0.0:
                    tot_perda_q = float(nums[7])
                    break
            continue
        if not em_completo:
            continue

        m_bus = re.match(r"^\s*(\d+)\s+\d+\s+\d\s+([\d.]+)\s+([\d.-]+)", l)
        if m_bus:
            barra_atual = int(m_bus.group(1))
            v_pu[barra_atual] = float(m_bus.group(2))
            continue

        m_br = re.match(
            r"^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s*(SUP)?\s*([\d.]+)%\s+(\d+)\s+.+?\s+1\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+).*?\s+([\d.-]+)\s+([\d.-]+)\s*$",
            l,
        )
        if m_br and barra_atual is not None:
            pct = float(m_br.group(2))
            para = int(m_br.group(3))
            p_val = float(m_br.group(4))
            q_val = float(m_br.group(5))
            s_mva = float(m_br.group(6))
            dp = float(m_br.group(7))
            dq = float(m_br.group(8))
            chave = (min(barra_atual, para), max(barra_atual, para))
            reg = fluxos.setdefault(chave, {
                "pct_max": 0.0, "s_max": 0.0, "dp": dp, "dq": dq,
                "p_env": 0.0, "q_env": 0.0, "de_p": barra_atual, "para_p": para,
            })
            if pct > reg["pct_max"]:
                reg["pct_max"] = pct
            if s_mva > reg["s_max"]:
                reg["s_max"] = s_mva
            if p_val > 0 or (p_val == 0 and barra_atual < para):
                reg["p_env"] = p_val
                reg["q_env"] = q_val
                reg["de_p"] = barra_atual
                reg["para_p"] = para

    return {
        "v": v_pu,
        "fluxos": fluxos,
        "tot_ger_p": tot_ger_p,
        "tot_car_p": tot_car_p,
        "tot_perda_p": tot_perda_p,
        "tot_perda_q": tot_perda_q,
    }


def calcular_limites_ramo(r_pu: float, x_pu: float, b_pu: float, vk: float, vm: float, sbase: float) -> dict:
    """Calcula Pmax estático (sem perdas e com modelo pi exato) e limite prático (delta=30°)."""
    # 1. Sem perdas (V1*V2 / X) na tensão nominal (1,0 pu) e nas tensões do caso base
    pmax_nom = (1.0 * 1.0 / x_pu) * sbase
    pmax_real = (vk * vm / x_pu) * sbase

    # 2. Modelo pi exato com resistência R: A = 1 + Z*Ysh/2, B = Z
    z = complex(r_pu, x_pu)
    y_sh = 1j * b_pu
    A = 1.0 + z * y_sh / 2.0
    B = z
    alpha = np.angle(A)
    beta = np.angle(B)
    # Máxima potência recebida na barra m (para delta = beta): V_k*V_m/|B| - |A|*V_m^2/|B|*cos(beta-alpha)
    pmax_pi_rec = ((vk * vm / abs(B)) - (abs(A) * (vm ** 2) / abs(B)) * np.cos(beta - alpha)) * sbase
    # Máxima potência enviada na barra k
    pmax_pi_env = ((abs(A) * (vk ** 2) / abs(B)) * np.cos(beta - alpha) + (vk * vm / abs(B)))
    # Correção: envio máximo com perda ocorre para sinal - no segundo termo? P_send = |A|V_k^2/|B| cos(beta-alpha) - V_k V_m/|B| cos(beta+delta)
    # Em delta = pi - beta (180 - beta), -cos(beta+delta) = +1 -> P_send_max = |A|V_k^2/|B| cos(beta-alpha) + V_k V_m/|B|
    # Mantemos pmax_pi_rec (potência máxima entregue ao receptor) como métrica padrão de transmissão!
    p_pratico_30 = pmax_real * np.sin(np.radians(30.0))

    return {
        "pmax_nom": pmax_nom,
        "pmax_real": pmax_real,
        "pmax_pi_rec": pmax_pi_rec,
        "p_pratico_30": p_pratico_30,
    }


def gerar_figura_c(tabela: list[dict]) -> None:
    """Gera figura dupla: (a) carregamento frente a Cn/Ce e (b) perdas ativas por circuito."""
    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": "#444444"})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.6), dpi=300)

    labels = [f"{r['de']}–{r['pa']}\n({r['tipo']})" for r in tabela]
    x = np.arange(len(tabela))
    carreg = [r["pct_cn"] for r in tabela]
    cores_barra = ["#2b5c8f" if r["tipo"] == "Trafo" else "#1f8a70" for r in tabela]

    # Painel (a): Carregamento (%)
    bars1 = ax1.bar(x, carreg, color=cores_barra, width=0.62, zorder=3)
    ax1.axhline(100.0, color="#c62828", linestyle="--", linewidth=1.3, label="Limite Normal ($C_n = 100\\%$)", zorder=4)
    ax1.axhline(110.0, color="#6a1b9a", linestyle=":", linewidth=1.2, label="Emergência LTs ($C_e = 110\\%$)", zorder=4)
    for b, val in zip(bars1, carreg):
        ax1.text(b.get_x() + b.get_width() / 2, val + 1.8, f"{val:.1f}%", ha="center", va="bottom", fontsize=7.8)

    ax1.set_title("(a) Estado de Carregamento Atual dos Circuitos", fontweight="bold", pad=8)
    ax1.set_ylabel("Carregamento (% de $C_n$)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8)
    ax1.set_ylim(0, 122)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.55, zorder=0)
    ax1.legend(loc="upper right", fontsize=8, frameon=True)

    # Painel (b): Perdas Ativas (MW)
    lts = [r for r in tabela if r["tipo"] == "LT"]
    x_lt = np.arange(len(lts))
    perdas_lt = [r["dp"] for r in lts]
    tot_p = sum(perdas_lt)
    bars2 = ax2.bar(x_lt, perdas_lt, color="#d95f02", width=0.58, zorder=3)
    for b, val in zip(bars2, perdas_lt):
        pct_p = (val / tot_p) * 100.0
        ax2.text(
            b.get_x() + b.get_width() / 2,
            val + 0.04,
            f"{val:.2f} MW\n({pct_p:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=7.3,
        )

    ax2.set_title(f"(b) Perdas Ativas por LT (Total = {tot_p:.2f} MW; Trafos = 0 MW)", fontweight="bold", pad=8)
    ax2.set_ylabel("Perda Ativa (MW)")
    ax2.set_xticks(x_lt)
    ax2.set_xticklabels([f"{r['de']}–{r['pa']}" for r in lts], fontsize=8.5)
    ax2.set_ylim(0, max(perdas_lt) * 1.24)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.55, zorder=0)

    fig.suptitle("Estado Operativo dos Circuitos no Caso Base (Letra c — ANAREDE)", fontsize=11.5, fontweight="bold", y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.94])

    for ext in ("pdf", "png"):
        fig.savefig(SAIDA_FIG / f"fig_letra_c_estado_linhas.{ext}", bbox_inches="tight")
    plt.close(fig)


def _fmt(val: float, casas: int = 1) -> str:
    """Formata número decimal com vírgula para tabelas LaTeX em português."""
    return f"{val:.{casas}f}".replace(".", ",")


def gerar_tabelas_latex(tabela: list[dict], rel: dict) -> str:
    """Gera tabelas LaTeX prontas para o artigo IEEE."""
    linhas_cap = [
        "\\begin{table*}[!t]",
        "\\centering",
        "\\caption{Capacidade máxima transmissível, carregamento atual e estado operativo dos circuitos no Caso Base (ANAREDE).}",
        "\\label{tab:capacidade_letra_c}",
        "\\scriptsize",
        "\\begin{tabular}{c c r r r r r r c}",
        "\\hline",
        "\\textbf{Circuito} & \\textbf{Tipo} & \\textbf{$P_{\\text{máx,est}}$ (MW)}$^{*}$ & \\textbf{$P_{\\text{máx},\\pi}$ (MW)} & \\textbf{$C_n$ (MVA)} & \\textbf{$C_e$ (MVA)} & \\textbf{$S_{\\text{atual}}$ (MVA)} & \\textbf{Carreg. (\\%)} & \\textbf{Folga ($C_n$)} \\\\",
        "\\hline",
    ]
    for r in tabela:
        linhas_cap.append(
            f"{r['de']}--{r['pa']} & {r['tipo']} & {_fmt(r['pmax_real'], 1)} & {_fmt(r['pmax_pi_rec'], 1)} & "
            f"{r['cn']:.0f} & {r['ce']:.0f} & {_fmt(r['s_max'], 1)} & {_fmt(r['pct_cn'], 1)}\\% & {_fmt(100.0 - r['pct_cn'], 1)}\\% \\\\"
        )
    linhas_cap += [
        "\\hline",
        "\\multicolumn{9}{l}{\\footnotesize $^{*}$Calculado com $V_k V_m / X_{km}$ usando as tensões do Caso Base. Limites térmicos $C_n$ e $C_e$ conforme Adendo~I (OBS.~iii e vi).}",
        "\\end{tabular}",
        "\\end{table*}",
    ]

    tot_p = sum(r["dp"] for r in tabela)
    tot_q = sum(r["dq"] for r in tabela)
    linhas_per = [
        "\\begin{table}[!t]",
        "\\centering",
        "\\caption{Perdas ativas e reativas nos circuitos no Caso Base (ANAREDE).}",
        "\\label{tab:perdas_letra_c}",
        "\\scriptsize",
        "\\begin{tabular}{c c r r r}",
        "\\hline",
        "\\textbf{Circuito} & \\textbf{Tipo} & \\textbf{$\\Delta P$ (MW)} & \\textbf{Part. $\\Delta P$ (\\%)} & \\textbf{$\\Delta Q$ (Mvar)} \\\\",
        "\\hline",
    ]
    for r in tabela:
        part = (r["dp"] / tot_p * 100.0) if tot_p > 0 else 0.0
        linhas_per.append(
            f"{r['de']}--{r['pa']} & {r['tipo']} & {_fmt(r['dp'], 2)} & {_fmt(part, 1)}\\% & {_fmt(r['dq'], 2)} \\\\"
        )
    linhas_per += [
        "\\hline",
        f"\\textbf{{Total}} & --- & \\textbf{{{_fmt(tot_p, 2)}}} & \\textbf{{100,0\\%}} & \\textbf{{{_fmt(tot_q, 2)}}} \\\\",
        "\\hline",
        "\\end{tabular}",
        "\\end{table}",
    ]

    return "\n".join(linhas_cap) + "\n\n" + "\n".join(linhas_per) + "\n"


def main() -> None:
    sbase, ramos = ler_pwf_dlin(BASE_DIR / "STB9_BASE.PWF")
    rel = ler_rlin_base(BASE_DIR / "Letra B" / "RLIN_base.rel")
    v = rel["v"]

    tabela = []
    for r in ramos:
        chave = (min(r["de"], r["pa"]), max(r["de"], r["pa"]))
        fx = rel["fluxos"][chave]
        lim = calcular_limites_ramo(r["r_pu"], r["x_pu"], r["b_pu"], v[r["de"]], v[r["pa"]], sbase)
        # Normalizar exibicao de sentido no circuito conforme RLIN/STB9_BASE
        de_ord, pa_ord = chave
        tabela.append({
            "de": de_ord,
            "pa": pa_ord,
            "tipo": r["tipo"],
            "r_pu": r["r_pu"],
            "x_pu": r["x_pu"],
            "cn": r["cn"],
            "ce": r["ce"],
            "s_max": fx["s_max"],
            "pct_cn": fx["pct_max"],
            "dp": fx["dp"],
            "dq": fx["dq"],
            "p_env": fx["p_env"],
            **lim,
        })

    # Ordenar: trafos primeiro, depois LTs em ordem crescente
    tabela.sort(key=lambda item: (0 if item["tipo"] == "Trafo" else 1, item["de"], item["pa"]))

    gerar_figura_c(tabela)

    # Corrigir virgula apenas nos campos numericos sem afetar tags LaTeX (ex: \textwidth, 0.99)
    tex_raw = gerar_tabelas_latex(tabela, rel)
    # Substituicao segura: no script acima ja vamos formatar numeros direto para nao tocar em \begin{...}
    (PASTA_C / "tabela_letra_c_latex.tex").write_text(
        tex_raw.replace("\\begin{table*}[!t]", "\\begin{table*}[!t]").replace("0,9\\columnwidth", "0.9\\columnwidth"),
        encoding="utf-8",
    )

    linhas_out = [
        f"Caso Base: Geracao={rel['tot_ger_p']:.1f} MW | Carga={rel['tot_car_p']:.1f} MW | Perdas={rel['tot_perda_p']:.1f} MW / {rel['tot_perda_q']:.1f} Mvar",
        "-" * 106,
        f"{'Circ':<7} {'Tipo':<6} {'Pmax_est':>9} {'Pmax_pi':>9} {'P_pr30':>8} {'Cn':>6} {'Ce':>6} {'S_atual':>8} {'Carreg':>8} {'dP(MW)':>8} {'dQ(Mvar)':>9}",
        "-" * 106,
    ]
    for r in tabela:
        linhas_out.append(
            f"{r['de']}-{r['pa']:<5} {r['tipo']:<6} {r['pmax_real']:9.1f} {r['pmax_pi_rec']:9.1f} "
            f"{r['p_pratico_30']:8.1f} {r['cn']:6.0f} {r['ce']:6.0f} {r['s_max']:8.1f} "
            f"{r['pct_cn']:7.1f}% {r['dp']:8.2f} {r['dq']:9.2f}"
        )
    linhas_out.append("-" * 106)
    linhas_out.append(f"Soma exata circuitos: dP = {sum(r['dp'] for r in tabela):.2f} MW | dQ = {sum(r['dq'] for r in tabela):.2f} Mvar")

    texto_out = "\n".join(linhas_out)
    (PASTA_C / "saida_letra_c.txt").write_text(texto_out + "\n", encoding="utf-8")
    print(texto_out)


if __name__ == "__main__":
    main()
