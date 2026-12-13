"""Geração de gráficos e tabelas-resumo da Letra D a partir dos relatórios .rel do ANAREDE."""

from pathlib import Path
import re
import matplotlib.pyplot as plt
import numpy as np


BASE_DIR = Path(__file__).resolve().parent.parent
SAIDA_FIG = Path(__file__).resolve().parent / "figuras"
SAIDA_FIG.mkdir(parents=True, exist_ok=True)

LINHAS_LT = [(3, 5), (3, 8), (4, 6), (4, 7), (5, 7), (6, 8), (7, 9), (8, 9)]
TODOS_CIRCUITOS = [(1, 3), (2, 4)] + LINHAS_LT

PATAMARES = [25, 50, 100, 125, 150]
CORES = {25: "#1f77b4", 50: "#2ca02c", 100: "#222222", 125: "#ff7f0e", 150: "#d62728"}
MARCADORES = {25: "o", 50: "s", 100: "^", 125: "D", 150: "v"}

CENARIOS = {
    "B7": {
        "titulo": "Variação de Carga na Barra 7 (Barras 8 e 9 em 100%)",
        "arquivos": {
            25: BASE_DIR / "Letra D/cenarios/B7/B7_25.rel",
            50: BASE_DIR / "Letra D/cenarios/B7/B7_50.rel",
            100: BASE_DIR / "Letra B/RLIN_base.rel",
            125: BASE_DIR / "Letra D/cenarios/B7/B7_125.rel",
            150: BASE_DIR / "Letra D/cenarios/B7/B7_150.rel",
        },
    },
    "B8": {
        "titulo": "Variação de Carga na Barra 8 (Barras 7 e 9 em 100%)",
        "arquivos": {
            25: BASE_DIR / "Letra D/cenarios/B8/B8_25.rel",
            50: BASE_DIR / "Letra D/cenarios/B8/B8_50.rel",
            100: BASE_DIR / "Letra B/RLIN_base.rel",
            125: BASE_DIR / "Letra D/cenarios/B8/B8_125.rel",
            150: BASE_DIR / "Letra D/cenarios/B8/B8_150.rel",
        },
    },
    "B9": {
        "titulo": "Variação de Carga na Barra 9 (Barras 7 e 8 em 100%)",
        "arquivos": {
            25: BASE_DIR / "Letra D/cenarios/B9/B9_25.rel",
            50: BASE_DIR / "Letra D/cenarios/B9/B9_50.rel",
            100: BASE_DIR / "Letra B/RLIN_base.rel",
            125: BASE_DIR / "Letra D/cenarios/B9/B9_125.rel",
            150: BASE_DIR / "Letra D/cenarios/B9/B9_150.rel",
        },
    },
    "ALL": {
        "titulo": "Variação Simultânea de Carga nas Barras 7, 8 e 9",
        "arquivos": {
            25: BASE_DIR / "Letra D/cenarios/ALL/ALL_25.rel",
            50: BASE_DIR / "Letra D/cenarios/ALL/ALL_50.rel",
            100: BASE_DIR / "Letra B/RLIN_base.rel",
            125: BASE_DIR / "Letra D/cenarios/ALL/ALL_125.rel",
            150: BASE_DIR / "Letra D/cenarios/ALL/ALL_150.rel",
        },
    },
}


def ler_relatorio(caminho: Path) -> dict:
    """Extrai tensões, ângulos, geração, carregamentos (%) e perdas ativas de um .rel."""
    linhas = caminho.read_text(encoding="latin-1").splitlines()
    v_pu: dict[int, float] = {}
    ang_deg: dict[int, float] = {}
    perdas_p: dict[tuple[int, int], float] = {}
    carreg: dict[tuple[int, int], float] = {}
    pg1, qg1, qg2 = 0.0, 0.0, 0.0
    perda_total = 0.0
    carga_total = 0.0

    em_completo = False
    barra_atual = None

    for idx, linha in enumerate(linhas):
        if "RELATORIO COMPLETO DO SISTEMA" in linha:
            em_completo = True
            continue
        if "TOTAIS DA AREA" in linha:
            em_completo = False
            for j in range(idx + 1, min(idx + 12, len(linhas))):
                m = re.match(
                    r"\s*([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+[\d.-]+\s+[\d.-]+\s+[\d.-]+\s+[\d.-]+\s+([\d.-]+)",
                    linhas[j],
                )
                if m:
                    carga_total = float(m.group(3))
                    perda_total = float(m.group(4))
                    break
            continue

        if not em_completo:
            continue

        m_barra = re.match(r"^\s*(\d+)\s+\d+\s+\d\s+([\d.]+)\s+([\d.-]+)", linha)
        if m_barra:
            barra_atual = int(m_barra.group(1))
            v_pu[barra_atual] = float(m_barra.group(2))
            if barra_atual == 1:
                pg1 = float(m_barra.group(3))
            continue

        m_ger = re.match(r"^\s*Bar-(\d)\s+Ger\d\s+([\d.-]+)\s+([\d.-]+)", linha)
        if m_ger:
            gnum = int(m_ger.group(1))
            ang_deg[gnum] = float(m_ger.group(2))
            if gnum == 1:
                qg1 = float(m_ger.group(3))
            elif gnum == 2:
                qg2 = float(m_ger.group(3))
            continue

        m_ang = re.match(r"^\s*Bar-\d.*?\s+([\d.-]+)\s+[\d.-]+\s+[\d.-]+\s+[\d.-]+\s*$", linha)
        if m_ang and barra_atual is not None and barra_atual not in ang_deg:
            ang_deg[barra_atual] = float(m_ang.group(1))

        m_ramo = re.match(
            r"^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s*(SUP)?\s*([\d.]+)%\s+(\d+)\s+.+?\s+1\s+[\d.-]+\s+[\d.-]+\s+[\d.-]+.*?\s+([\d.-]+)\s+([\d.-]+)\s*$",
            linha,
        )
        if m_ramo and barra_atual is not None:
            pct = float(m_ramo.group(2))
            para = int(m_ramo.group(3))
            ploss = float(m_ramo.group(4))
            chave = (min(barra_atual, para), max(barra_atual, para))
            perdas_p[chave] = ploss
            carreg[chave] = max(carreg.get(chave, 0.0), pct)

    return {
        "v": v_pu,
        "perdas_p": perdas_p,
        "carreg": carreg,
        "perda_total": perda_total,
        "carga_total": carga_total,
        "pg1": pg1,
        "qg1": qg1,
        "qg2": qg2,
    }


def plotar_bloco(codigo: str, dados_bloco: dict[int, dict], titulo: str) -> None:
    """Gera figura dupla (perfil de tensão + perdas nas LTs) para um bloco de variação."""
    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": "#444444"})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.7), dpi=300)

    barras_x = np.arange(1, 10)
    # Painel (a): Perfil de Tensão
    ax1.axhspan(0.95, 1.05, color="#e6f4ea", alpha=0.6, zorder=0, label="Faixa operativa (0,95–1,05 pu)")
    ax1.axhline(1.05, color="#b00020", linestyle="--", linewidth=1.1, zorder=1)
    ax1.axhline(0.95, color="#b00020", linestyle="--", linewidth=1.1, zorder=1)

    for p in PATAMARES:
        tensoes = [dados_bloco[p]["v"][b] for b in range(1, 10)]
        estilo = "--" if p == 100 else "-"
        espessura = 2.1 if p in (100, 150) else 1.6
        rotulo = f"{p}% (Caso Base)" if p == 100 else f"{p}%"
        ax1.plot(
            barras_x,
            tensoes,
            color=CORES[p],
            marker=MARCADORES[p],
            linestyle=estilo,
            linewidth=espessura,
            markersize=5.5,
            label=rotulo,
            zorder=3,
        )

    ax1.set_title("(a) Perfil de Tensão nas 9 Barras", fontweight="bold", pad=8)
    ax1.set_xlabel("Barra")
    ax1.set_ylabel("Tensão (pu)")
    ax1.set_xticks(barras_x)
    ax1.set_xticklabels([f"B{b}" for b in barras_x])
    ymin = min(min(dados_bloco[p]["v"].values()) for p in PATAMARES)
    ymax = max(max(dados_bloco[p]["v"].values()) for p in PATAMARES)
    ax1.set_ylim(min(0.92, ymin - 0.025), max(1.065, ymax + 0.015))
    ax1.grid(True, linestyle=":", alpha=0.55)
    ax1.legend(loc="lower left", fontsize=8, frameon=True, framealpha=0.92, ncol=2)

    # Painel (b): Perdas Ativas por LT
    x_lt = np.arange(len(LINHAS_LT))
    larg = 0.16
    deslocamentos = np.linspace(-2 * larg, 2 * larg, len(PATAMARES))
    for k, p in enumerate(PATAMARES):
        valores_perda = [dados_bloco[p]["perdas_p"][lt] for lt in LINHAS_LT]
        tot = dados_bloco[p]["perda_total"]
        ax2.bar(
            x_lt + deslocamentos[k],
            valores_perda,
            width=larg,
            color=CORES[p],
            alpha=0.9,
            label=f"{p}% (Total: {tot:.1f} MW)",
            zorder=3,
        )

    ax2.set_title("(b) Perdas Ativas por Linha de Transmissão (Trafos = 0 MW)", fontweight="bold", pad=8)
    ax2.set_xlabel("Linha de Transmissão (De–Para)")
    ax2.set_ylabel("Perda Ativa (MW)")
    ax2.set_xticks(x_lt)
    ax2.set_xticklabels([f"{a}–{b}" for a, b in LINHAS_LT])
    ax2.grid(True, axis="y", linestyle=":", alpha=0.55, zorder=0)
    ax2.legend(loc="upper right", fontsize=8, frameon=True, framealpha=0.92)

    fig.suptitle(titulo, fontsize=11.5, fontweight="bold", y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.94])

    for ext in ("pdf", "png"):
        fig.savefig(SAIDA_FIG / f"fig_letra_d_{codigo}.{ext}", bbox_inches="tight")
    plt.close(fig)


def plotar_resumo_comparativo(todos_dados: dict[str, dict[int, dict]]) -> None:
    """Gera figura comparativa do carregamento máximo das linhas e perdas totais."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.4), dpi=300)
    blocos = ["B7", "B8", "B9", "ALL"]
    nomes = ["Só Barra 7", "Só Barra 8", "Só Barra 9", "Simultâneo (7+8+9)"]
    x = np.arange(len(blocos))
    larg = 0.16
    desloc = np.linspace(-2 * larg, 2 * larg, len(PATAMARES))

    for k, p in enumerate(PATAMARES):
        perdas_tot = [todos_dados[b][p]["perda_total"] for b in blocos]
        vmax_load = [max(todos_dados[b][p]["carreg"].values()) for b in blocos]
        ax1.bar(x + desloc[k], perdas_tot, width=larg, color=CORES[p], label=f"{p}%", zorder=3)
        ax2.bar(x + desloc[k], vmax_load, width=larg, color=CORES[p], label=f"{p}%", zorder=3)

    ax1.set_title("(a) Perdas Ativas Totais na Rede", fontweight="bold")
    ax1.set_ylabel("Perdas Totais (MW)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(nomes, rotation=10)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.55, zorder=0)
    ax1.legend(loc="upper left", fontsize=8, ncol=2)

    ax2.axhline(100.0, color="#b00020", linestyle="--", linewidth=1.2, label="Limite Normal (100%)", zorder=4)
    ax2.set_title("(b) Maior Carregamento de Circuito (MVA / Cn)", fontweight="bold")
    ax2.set_ylabel("Carregamento Máximo (%)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(nomes, rotation=10)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.55, zorder=0)
    ax2.legend(loc="upper left", fontsize=8, ncol=2)

    fig.suptitle("Comparação Global dos Cenários de Variação de Carga (Letra d)", fontsize=11.5, fontweight="bold", y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.94])

    for ext in ("pdf", "png"):
        fig.savefig(SAIDA_FIG / f"fig_letra_d_resumo.{ext}", bbox_inches="tight")
    plt.close(fig)


def salvar_tabela_latex(todos_dados: dict[str, dict[int, dict]]) -> None:
    """Salva tabela-resumo LaTeX de todos os cenários da Letra D."""
    linhas_tex = [
        "\\begin{table*}[t]",
        "\\centering",
        "\\caption{Resumo operativo dos cenários de variação de carga nas barras 7, 8 e 9 (ANAREDE).}",
        "\\label{tab:resumo_letra_d}",
        "\\scriptsize",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{l c r c c c r r c}",
        "\\hline",
        "\\textbf{Cenário} & \\textbf{Patamar} & \\textbf{Carga (MW)} & \\textbf{$V_{\\min}$ (pu)} & \\textbf{$V_{\\max}$ (pu)} & \\textbf{Perda $P$ (MW)} & \\textbf{$P_{g1}$ (MW)} & \\textbf{Maior Carreg.} & \\textbf{Violações} \\\\",
        "\\hline",
    ]

    rotulos = {"B7": "Só B7", "B8": "Só B8", "B9": "Só B9", "ALL": "B7+B8+B9"}
    for blk in ["B7", "B8", "B9", "ALL"]:
        for p in PATAMARES:
            d = todos_dados[blk][p]
            bmin = min(d["v"], key=d["v"].get)
            bmax = max(d["v"], key=d["v"].get)
            vmin = d["v"][bmin]
            vmax = d["v"][bmax]
            rmax = max(d["carreg"], key=d["carreg"].get)
            lmax = d["carreg"][rmax]

            viol = []
            if vmin < 0.95:
                viol.append("Subtensão")
            if vmax > 1.05:
                viol.append("Sobretensão")
            if lmax > 100.0:
                viol.append("SUP")
            if d["pg1"] > 250.0:
                viol.append("$P_{g1}>250$")
            if d["qg1"] > 122.0 or d["qg2"] > 96.0:
                viol.append("$Q_g>Q_{\\max}$")
            viol_str = ", ".join(viol) if viol else "Nenhuma"

            fcm = lambda x: f"{x:.1f}".replace(".", ",")
            fv = lambda x: f"{x:.3f}".replace(".", ",")
            linhas_tex.append(
                f"{rotulos[blk]} & {p}\\% & {fcm(d['carga_total'])} & "
                f"{fv(vmin)} (B{bmin}) & {fv(vmax)} (B{bmax}) & {fcm(d['perda_total'])} & "
                f"{fcm(d['pg1'])} & {rmax[0]}--{rmax[1]} ({fcm(lmax)}\\%) & {viol_str} \\\\"
            )
        linhas_tex.append("\\hline")

    linhas_tex += ["\\end{tabular}}", "\\end{table*}"]
    out = Path(__file__).resolve().parent / "tabela_letra_d_latex.tex"
    out.write_text("\n".join(linhas_tex) + "\n", encoding="utf-8")


def main() -> None:
    todos_dados: dict[str, dict[int, dict]] = {}
    for codigo, cfg in CENARIOS.items():
        todos_dados[codigo] = {p: ler_relatorio(arq) for p, arq in cfg["arquivos"].items()}
        plotar_bloco(codigo, todos_dados[codigo], cfg["titulo"])

    plotar_resumo_comparativo(todos_dados)
    salvar_tabela_latex(todos_dados)

    print("Figuras salvas em:", SAIDA_FIG)
    for f in sorted(SAIDA_FIG.iterdir()):
        print(" -", f.name)


if __name__ == "__main__":
    main()
