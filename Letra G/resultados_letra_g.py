"""Letra G - Proposta de BESS no STB-9: figuras e tabelas a partir dos relatorios do ANAREDE.

Entradas (ANAREDE, metodo Newton-Raphson com opcao QLIM nos casos BESS):
  Baselines (sem BESS):
    - ../Letra D/cenarios/ALL/ALL_25.rel, ALL_125.rel, ALL_150.rel
    - ../Letra B/RBAR_base.rel e ../Letra B/RLIN_base.rel (100%)
  Casos BESS (pasta atual):
    - G1_125_BESS_B7.rel, G2_125_BESS_B8.rel, G3_125_BESS_B9.rel   (Etapa 1: alocacao a 125%, 50 MW / +-40 Mvar)
    - G4_base_BESS_B9_standby.rel                                   (Etapa 2: base 100%, V=0,99 pu, P=0 MW)
    - G5_T25_BESS_B9_carga.rel                                      (Etapa 2: carga leve 25%, carga 40 MW)
    - G6_T150_BESS_B9_descarga.rel                                  (Etapa 2: pico 150%, descarga 100 MW)

Saidas:
  - figuras/fig_letra_g_alocacao.pdf / .png
  - figuras/fig_letra_g_ciclo_diario.pdf / .png
  - tabela_letra_g_alocacao_latex.tex
  - tabela_letra_g_operacao_latex.tex
  - resumo_letra_g.txt

Executar a partir da pasta "Letra G":  python resultados_letra_g.py
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ / "Letra E"))
from ler_anarede import ler_rel, carregamento  # noqa: E402

FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

COR_SEM = "#7f8c8d"
COR_B7 = "#3b82f6"
COR_B8 = "#f59e0b"
COR_B9 = "#16a34a"
COR_ANT = "#257de0"
COR_DEP = "#f47230"
CINZA = "#666666"

vr = lambda x, d=3: f"{x:.{d}f}".replace(".", "{,}")
vr_txt = lambda x, d=1: f"{x:.{d}f}".replace(".", ",")


def extrair_metricas(res_barras, res_linhas=None):
    """Extrai indicadores principais de um relatorio do ANAREDE."""
    rl = res_linhas or res_barras
    b = res_barras["barras"]
    vmin_bus, vmin_val = min(((k, v["V"]) for k, v in b.items()), key=lambda t: t[1])
    vmax_bus, vmax_val = max(((k, v["V"]) for k, v in b.items()), key=lambda t: t[1])
    return dict(
        V=[b[i]["V"] for i in range(1, 10)],
        vmin=vmin_val,
        vmin_bus=vmin_bus,
        vmax=vmax_val,
        vmax_bus=vmax_bus,
        V9=b[9]["V"],
        Pg1=b[1]["Pg"],
        Qg1=b[1]["Qg"],
        Qg2=b[2]["Qg"],
        T13=carregamento(rl, 1, 3),
        L38=carregamento(rl, 3, 8),
        perdas=rl["perdas_mw"],
    )


# ---------------- Leitura dos relatorios do ANAREDE ----------------
sem_25 = ler_rel(RAIZ / "Letra D/cenarios/ALL/ALL_25.rel")
sem_100_b = ler_rel(RAIZ / "Letra B/RBAR_base.rel")
sem_100_l = ler_rel(RAIZ / "Letra B/RLIN_base.rel")
sem_125 = ler_rel(RAIZ / "Letra D/cenarios/ALL/ALL_125.rel")
sem_150 = ler_rel(RAIZ / "Letra D/cenarios/ALL/ALL_150.rel")

g1_b7 = ler_rel(AQUI / "G1_125_BESS_B7.rel")
g2_b8 = ler_rel(AQUI / "G2_125_BESS_B8.rel")
g3_b9 = ler_rel(AQUI / "G3_125_BESS_B9.rel")
g4_base = ler_rel(AQUI / "G4_base_BESS_B9_standby.rel")
g5_t25 = ler_rel(AQUI / "G5_T25_BESS_B9_carga.rel")
g6_t150 = ler_rel(AQUI / "G6_T150_BESS_B9_descarga.rel")

for nome, rel in [
    ("G1", g1_b7), ("G2", g2_b8), ("G3", g3_b9),
    ("G4", g4_base), ("G5", g5_t25), ("G6", g6_t150),
]:
    assert rel["convergiu"], f"{nome} nao convergiu!"
    assert len(rel["barras"]) == 9, f"{nome} nao tem 9 barras!"

# Garante que os limites reativos do inversor do BESS foram respeitados (QLIM ativo)
assert g1_b7["barras"][7]["Qg"] <= 40.05
assert g2_b8["barras"][8]["Qg"] <= 40.05
assert g3_b9["barras"][9]["Qg"] <= 40.05
assert abs(g4_base["barras"][9]["Qg"]) <= 75.05
assert abs(g5_t25["barras"][9]["Qg"]) <= 75.05
assert abs(g6_t150["barras"][9]["Qg"]) <= 75.05

m_s25 = extrair_metricas(sem_25)
m_s100 = extrair_metricas(sem_100_b, sem_100_l)
m_s125 = extrair_metricas(sem_125)
m_s150 = extrair_metricas(sem_150)

m_g1 = extrair_metricas(g1_b7)
m_g2 = extrair_metricas(g2_b8)
m_g3 = extrair_metricas(g3_b9)
m_g4 = extrair_metricas(g4_base)
m_g5 = extrair_metricas(g5_t25)
m_g6 = extrair_metricas(g6_t150)


# ---------------- Figura 1: Alocacao do BESS a 125% (Etapa 1) ----------------
x = np.arange(1, 10)
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.85), gridspec_kw={"width_ratios": [1.35, 1.0]})

ax = axs[0]
ax.axhspan(0.95, 1.05, color="#efefef", zorder=0)
for y, txt in ((0.95, "0,95"), (1.05, "1,05")):
    ax.axhline(y, color=CINZA, lw=0.8, ls="--", zorder=1)
    ax.text(9.35, y, txt, fontsize=7, color=CINZA, va="center", clip_on=False)

series_etapa1 = [
    ("Sem BESS (125%)", m_s125["V"], COR_SEM, "--", "o"),
    ("BESS Barra 7", m_g1["V"], COR_B7, "-", "s"),
    ("BESS Barra 8", m_g2["V"], COR_B8, "-", "^"),
    ("BESS Barra 9 (ótima)", m_g3["V"], COR_B9, "-", "D"),
]
for rot, vals, cor, ls, mk in series_etapa1:
    ax.plot(x, vals, color=cor, ls=ls, lw=1.8, marker=mk, ms=4.5, mec="white", mew=0.7, label=rot, zorder=3)

ax.set_title("(a) Perfil de tensão a 125%", fontsize=9)
ax.set_xticks(x)
ax.set_xlim(0.7, 9.3)
ax.set_xlabel("Barra")
ax.set_ylabel("Tensão (pu)")
ax.set_ylim(0.87, 1.06)
ax.grid(axis="y", color="#e5e5e5", lw=0.6)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower left", fontsize=7.5)

ax2 = axs[1]
cats = ["Sem\nBESS", "BESS\nB7", "BESS\nB8", "BESS\nB9"]
perdas_e1 = [m_s125["perdas"], m_g1["perdas"], m_g2["perdas"], m_g3["perdas"]]
vmins_e1 = [m_s125["vmin"], m_g1["vmin"], m_g2["vmin"], m_g3["vmin"]]
cores_e1 = [COR_SEM, COR_B7, COR_B8, COR_B9]
xpos = np.arange(len(cats))
bars = ax2.bar(xpos, perdas_e1, width=0.56, color=cores_e1, edgecolor="white", lw=1.0, zorder=2)
for b_rect, perd, vm in zip(bars, perdas_e1, vmins_e1):
    ax2.text(
        b_rect.get_x() + b_rect.get_width() / 2,
        perd + 0.22,
        f"{vr_txt(perd)} MW\n($V_{{\\min}}$={vr_txt(vm, 3)})",
        ha="center", va="bottom", fontsize=6.6,
    )
ax2.set_title("(b) Perdas ativas e $V_{\\min}$ a 125%", fontsize=9)
ax2.set_xticks(xpos)
ax2.set_xticklabels(cats, fontsize=8)
ax2.set_xlim(-0.62, 3.55)
ax2.set_ylabel("Perdas ativas totais (MW)")
ax2.set_ylim(0, 12.4)
ax2.grid(axis="y", color="#e5e5e5", lw=0.6)
ax2.set_axisbelow(True)

fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_g_alocacao.{ext}", dpi=300)
plt.close(fig)


# ---------------- Figura 2: Ciclo diario na Barra 9 (Etapa 2) ----------------
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.95), gridspec_kw={"width_ratios": [1.3, 1.0]})

ax = axs[0]
ax.axhspan(0.95, 1.05, color="#efefef", zorder=0)
for y, txt in ((0.95, "0,95"), (1.05, "1,05")):
    ax.axhline(y, color=CINZA, lw=0.8, ls="--", zorder=1)
    ax.text(9.35, y, txt, fontsize=7, color=CINZA, va="center", clip_on=False)

pares = [
    ("25% sem BESS", m_s25["V"], "#93c5fd", "--", "o"),
    ("25% BESS carga (-40 MW)", m_g5["V"], "#1d4ed8", "-", "o"),
    ("100% base sem BESS", m_s100["V"], "#9ca3af", "--", "s"),
    ("100% BESS standby (0 MW)", m_g4["V"], "#374151", "-", "s"),
    ("150% sem BESS*", m_s150["V"], "#fdba74", "--", "^"),
    ("150% BESS descarga (+100 MW)", m_g6["V"], "#ea580c", "-", "^"),
]
for rot, vals, cor, ls, mk in pares:
    ax.plot(x, vals, color=cor, ls=ls, lw=1.7, marker=mk, ms=4.0, mec="white", mew=0.6, label=rot, zorder=3)

ax.set_title("(a) Perfil de tensão por patamar", fontsize=9)
ax.set_xticks(x)
ax.set_xlim(0.7, 9.3)
ax.set_xlabel("Barra")
ax.set_ylabel("Tensão (pu)")
ax.set_ylim(0.78, 1.09)
ax.grid(axis="y", color="#e5e5e5", lw=0.6)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower left", fontsize=6.6, ncol=1)

ax2 = axs[1]
pat_lbls = ["25%\n(Carga)", "100%\n(Standby)", "150%\n(Descarga)"]
xp = np.arange(len(pat_lbls))
w = 0.36
pg1_sem = [m_s25["Pg1"], m_s100["Pg1"], m_s150["Pg1"]]
pg1_com = [m_g5["Pg1"], m_g4["Pg1"], m_g6["Pg1"]]
perd_sem = [m_s25["perdas"], m_s100["perdas"], m_s150["perdas"]]
perd_com = [m_g5["perdas"], m_g4["perdas"], m_g6["perdas"]]

b1 = ax2.bar(xp - w / 2, pg1_sem, w, color=COR_ANT, edgecolor="white", lw=1, label="Sem BESS", zorder=2)
b2 = ax2.bar(xp + w / 2, pg1_com, w, color=COR_DEP, edgecolor="white", lw=1, label="Com BESS (B9)", zorder=2)
ax2.axhline(250.0, color="#dc2626", lw=1.0, ls="--", zorder=3)
ax2.text(-0.42, 256.0, "Limite Ger1 (250 MW)", fontsize=6.8, color="#dc2626", ha="left")

for rect, val in list(zip(b1, pg1_sem)) + list(zip(b2, pg1_com)):
    if val > 180:
        ax2.text(rect.get_x() + rect.get_width() / 2, val - 12, f"{val:.0f}", ha="center", va="top", fontsize=7, color="white", fontweight="bold")
    else:
        ax2.text(rect.get_x() + rect.get_width() / 2, val + 5, f"{val:.0f}", ha="center", va="bottom", fontsize=7)

ax2.set_title("(b) Despacho do Ger1 ($P_{g1}$)", fontsize=9)
ax2.set_xticks(xp)
ax2.set_xticklabels(pat_lbls, fontsize=8)
ax2.set_ylabel("$P_{g1}$ (MW)")
ax2.set_ylim(0, 405)
ax2.grid(axis="y", color="#e5e5e5", lw=0.6)
ax2.set_axisbelow(True)
ax2.legend(frameon=False, loc="upper left", fontsize=7.5)

fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_g_ciclo_diario.{ext}", dpi=300)
plt.close(fig)


# ---------------- Tabela 1 LaTeX: Alocacao 125% ----------------
linhas_t1 = [
    ("Sem BESS$^{*}$", m_s125, "0{,}0", "0{,}0"),
    ("BESS na Barra 7 (G1)", m_g1, "50{,}0", "40{,}0"),
    ("BESS na Barra 8 (G2)", m_g2, "50{,}0", "40{,}0"),
    ("\\textbf{BESS na Barra 9 (G3)}", m_g3, "50{,}0", "40{,}0"),
]

tex1 = [
    r"\begin{table*}[!t]",
    r"\centering",
    r"\caption{Análise de sensibilidade locacional para alocação do BESS (50~MW / $\pm$40~Mvar) no cenário de sobrecarga de 125\%, obtida no ANAREDE (Newton-Raphson com QLIM).}",
    r"\label{tab:alocacao_bess_g}",
    r"\resizebox{\textwidth}{!}{%",
    r"\begin{tabular}{lccccccc}",
    r"\hline",
    r"Cenário (125\%) & $P_{\text{BESS}}$ / $Q_{\text{BESS}}$ & $V_{\min}$ (pu) [Barra] & $V_9$ (pu) & $P_{g1}$ (MW) & Trafo 1--3 (\%) & LT 3--8 (\%) & Perdas (MW) \\",
    r"\hline",
]
for nome, m, pb, qb in linhas_t1:
    pq = f"{pb} / {qb}"
    vmin_str = f"{vr(m['vmin'])} [B{m['vmin_bus']}]"
    if nome.startswith("\\textbf"):
        tex1.append(
            f"{nome} & {pq} & \\textbf{{{vmin_str}}} & \\textbf{{{vr(m['V9'])}}} & "
            f"\\textbf{{{vr(m['Pg1'], 1)}}} & \\textbf{{{vr(m['T13'], 1)}}} & "
            f"\\textbf{{{vr(m['L38'], 1)}}} & \\textbf{{{vr(m['perdas'], 1)}}} \\\\"
        )
    else:
        tex1.append(
            f"{nome} & {pq} & {vmin_str} & {vr(m['V9'])} & "
            f"{vr(m['Pg1'], 1)} & {vr(m['T13'], 1)} & {vr(m['L38'], 1)} & {vr(m['perdas'], 1)} \\\\"
        )
tex1 += [
    r"\hline",
    r"\multicolumn{8}{p{0.92\textwidth}}{\footnotesize $^{*}$Caso de referência \texttt{ALL\_125} da letra (d), em que o Ger1 ultrapassa sua capacidade ativa nominal (250~MW) e o trafo 1--3 opera acima de 100\%. Nos cenários G1--G3, o inversor atinge o teto reativo de +40~Mvar sob QLIM.}\\ ",
    r"\end{tabular}}",
    r"\end{table*}",
]
(AQUI / "tabela_letra_g_alocacao_latex.tex").write_text("\n".join(tex1) + "\n", encoding="utf-8")


# ---------------- Tabela 2 LaTeX: Ciclo diario na Barra 9 ----------------
linhas_t2 = [
    ("25\\% (Leve)", "Sem BESS", "0 / 0", m_s25),
    ("25\\% (Leve)", "Carga BESS (G5)", "$-$40{,}0 / $-$41{,}5", m_g5),
    ("100\\% (Base)", "Sem BESS", "0 / 0", m_s100),
    ("100\\% (Base)", "Standby BESS (G4)", "0{,}0 / $+$24{,}3", m_g4),
    ("150\\% (Ponta)", "Sem BESS$^{*}$", "0 / 0", m_s150),
    ("150\\% (Ponta)", "Descarga BESS (G6)", "$+$100{,}0 / $+$61{,}9", m_g6),
]

tex2 = [
    r"\begin{table*}[!t]",
    r"\centering",
    r"\caption{Desempenho operacional do sistema com o BESS definitivo na Barra~9 (100~MW / $\pm$75~Mvar / 400~MWh) ao longo do ciclo diário de carga, segundo os relatórios do ANAREDE (opção QLIM).}",
    r"\label{tab:operacao_bess_g}",
    r"\resizebox{\textwidth}{!}{%",
    r"\begin{tabular}{llccccccc}",
    r"\hline",
    r"Patamar & Condição / Modo & $P_{\text{BESS}}$ / $Q_{\text{BESS}}$ & $V_{\min}$ (pu) & $V_{\max}$ (pu) & $P_{g1}$ (MW) & Trafo 1--3 (\%) & LT 3--8 (\%) & Perdas (MW) \\",
    r"\hline",
]
for i, (pat, cond, pq, m) in enumerate(linhas_t2):
    tex2.append(
        f"{pat} & {cond} & {pq} & {vr(m['vmin'])} & {vr(m['vmax'])} & "
        f"{vr(m['Pg1'], 1)} & {vr(m['T13'], 1)} & {vr(m['L38'], 1)} & {vr(m['perdas'], 1)} \\\\"
    )
    if i in (1, 3):
        tex2.append(r"\hline")
tex2 += [
    r"\hline",
    r"\multicolumn{9}{p{0.94\textwidth}}{\footnotesize $^{*}$Resultado do item (d) obtido sem QLIM (com QLIM o caso não converge, pois ultrapassa o ponto de máximo carregamento). Valores positivos de $P_{\text{BESS}}$/$Q_{\text{BESS}}$ indicam injeção na rede; valores negativos indicam absorção (recarga ativa / compensação indutiva).}\\ ",
    r"\end{tabular}}",
    r"\end{table*}",
]
(AQUI / "tabela_letra_g_operacao_latex.tex").write_text("\n".join(tex2) + "\n", encoding="utf-8")


# ---------------- Resumo em texto ----------------
resumo = [
    "=== RESUMO LETRA G (ANAREDE NEWT + QLIM) ===",
    "--- Etapa 1: Alocacao 125% (50 MW / +-40 Mvar) ---",
    f"Sem BESS : Vmin={m_s125['vmin']:.3f} (B{m_s125['vmin_bus']}) | V9={m_s125['V9']:.3f} | Pg1={m_s125['Pg1']:.1f} | T1-3={m_s125['T13']:.1f}% | LT3-8={m_s125['L38']:.1f}% | Perdas={m_s125['perdas']:.1f} MW",
    f"BESS B7  : Vmin={m_g1['vmin']:.3f} (B{m_g1['vmin_bus']}) | V9={m_g1['V9']:.3f} | Pg1={m_g1['Pg1']:.1f} | Qbess={g1_b7['barras'][7]['Qg']:.1f} | T1-3={m_g1['T13']:.1f}% | LT3-8={m_g1['L38']:.1f}% | Perdas={m_g1['perdas']:.1f} MW",
    f"BESS B8  : Vmin={m_g2['vmin']:.3f} (B{m_g2['vmin_bus']}) | V9={m_g2['V9']:.3f} | Pg1={m_g2['Pg1']:.1f} | Qbess={g2_b8['barras'][8]['Qg']:.1f} | T1-3={m_g2['T13']:.1f}% | LT3-8={m_g2['L38']:.1f}% | Perdas={m_g2['perdas']:.1f} MW",
    f"BESS B9  : Vmin={m_g3['vmin']:.3f} (B{m_g3['vmin_bus']}) | V9={m_g3['V9']:.3f} | Pg1={m_g3['Pg1']:.1f} | Qbess={g3_b9['barras'][9]['Qg']:.1f} | T1-3={m_g3['T13']:.1f}% | LT3-8={m_g3['L38']:.1f}% | Perdas={m_g3['perdas']:.1f} MW",
    "--- Etapa 2: Ciclo Diario na Barra 9 (100 MW / +-75 Mvar) ---",
    f"25% Sem  : Vmin={m_s25['vmin']:.3f} Vmax={m_s25['vmax']:.3f} (B{m_s25['vmax_bus']}) | Pg1={m_s25['Pg1']:.1f} Qg1={m_s25['Qg1']:.1f} Qg2={m_s25['Qg2']:.1f} | T1-3={m_s25['T13']:.1f}% LT3-8={m_s25['L38']:.1f}% | Perdas={m_s25['perdas']:.1f} MW",
    f"25% BESS : Vmin={m_g5['vmin']:.3f} Vmax={m_g5['vmax']:.3f} (B{m_g5['vmax_bus']}) | Pg1={m_g5['Pg1']:.1f} Qg1={m_g5['Qg1']:.1f} Qg2={m_g5['Qg2']:.1f} Qbess={g5_t25['barras'][9]['Qg']:.1f} | T1-3={m_g5['T13']:.1f}% LT3-8={m_g5['L38']:.1f}% | Perdas={m_g5['perdas']:.1f} MW",
    f"100% Sem : Vmin={m_s100['vmin']:.3f} Vmax={m_s100['vmax']:.3f} | Pg1={m_s100['Pg1']:.1f} Qg1={m_s100['Qg1']:.1f} Qg2={m_s100['Qg2']:.1f} | T1-3={m_s100['T13']:.1f}% LT3-8={m_s100['L38']:.1f}% | Perdas={m_s100['perdas']:.1f} MW",
    f"100% BESS: Vmin={m_g4['vmin']:.3f} Vmax={m_g4['vmax']:.3f} | Pg1={m_g4['Pg1']:.1f} Qg1={m_g4['Qg1']:.1f} Qg2={m_g4['Qg2']:.1f} Qbess={g4_base['barras'][9]['Qg']:.1f} | T1-3={m_g4['T13']:.1f}% LT3-8={m_g4['L38']:.1f}% | Perdas={m_g4['perdas']:.1f} MW",
    f"150% Sem*: Vmin={m_s150['vmin']:.3f} Vmax={m_s150['vmax']:.3f} | Pg1={m_s150['Pg1']:.1f} Qg1={m_s150['Qg1']:.1f} Qg2={m_s150['Qg2']:.1f} | T1-3={m_s150['T13']:.1f}% LT3-8={m_s150['L38']:.1f}% | Perdas={m_s150['perdas']:.1f} MW",
    f"150% BESS: Vmin={m_g6['vmin']:.3f} Vmax={m_g6['vmax']:.3f} | Pg1={m_g6['Pg1']:.1f} Qg1={m_g6['Qg1']:.1f} Qg2={m_g6['Qg2']:.1f} Qbess={g6_t150['barras'][9]['Qg']:.1f} | T1-3={m_g6['T13']:.1f}% LT3-8={m_g6['L38']:.1f}% | Perdas={m_g6['perdas']:.1f} MW",
]
(AQUI / "resumo_letra_g.txt").write_text("\n".join(resumo) + "\n", encoding="utf-8")
print("\n".join(resumo))
print("Figuras e tabelas da Letra G geradas com sucesso!")
