"""Letra F - Figuras e tabelas a partir dos relatorios e curvas do ANAREDE (nenhum calculo de fluxo aqui).

Entradas (ANAREDE, opcoes NEWT + QLIM):
  Antes  : ../Letra D/cenarios/ALL/ALL_25|50|125|150.rel  e  ../Letra B/RBAR_base.rel (100%)
  Depois : casos_anarede/F1..F4_*.rel (25, 50, 100, 125%) e ../Letra E/RBAR_RLIN_ALL150_MITIGADO.rel (150%)
  Curvas P-V (Fluxo de Potencia Continuado): casos_anarede/PV_antes.plt e PV_depois.plt

Saidas: figuras/fig_letra_f_perfil, fig_letra_f_patamares, fig_letra_f_pv (.pdf e .png),
        tabela_letra_f_latex.tex, tabela_letra_f_patamares_latex.tex, resumo_letra_f.txt
Executar a partir da pasta "Letra F":  python resultados_letra_f.py
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ / "Letra E"))
from ler_anarede import ler_rel, ler_plt  # noqa: E402

FIG = AQUI / "figuras"; FIG.mkdir(exist_ok=True)
CARGA_BASE = 68 + 90 + 75          # MW nas barras 7, 8 e 9 (caso base)
COR_ANT, COR_DEP, CINZA = "#257de0", "#f47230", "#666666"
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
vr = lambda x, d=3: f"{x:.{d}f}".replace(".", "{,}")
V = lambda r: np.array([r["barras"][b]["V"] for b in range(1, 10)])

ANTES = {25: "Letra D/cenarios/ALL/ALL_25.rel", 50: "Letra D/cenarios/ALL/ALL_50.rel", 100: "Letra B/RBAR_base.rel",
         125: "Letra D/cenarios/ALL/ALL_125.rel", 150: "Letra D/cenarios/ALL/ALL_150.rel"}
DEPOIS = {25: "Letra F/casos_anarede/F1_ALL25_com_estrategia.rel", 50: "Letra F/casos_anarede/F2_ALL50_com_estrategia.rel",
          100: "Letra F/casos_anarede/F3_ALL100_com_estrategia.rel", 125: "Letra F/casos_anarede/F4_ALL125_com_estrategia.rel",
          150: "Letra E/RBAR_RLIN_ALL150_MITIGADO.rel"}
OPER = {25: "16,67 MW; desligados; 0,97 pu", 50: "33,33 MW; desligados; 1,00 pu", 100: "66,67 MW; desligados; 1,00 pu",
        125: "83,33 MW; ligados; 1,00 pu", 150: "100 MW; ligados; 1,00 pu"}
ant = {k: ler_rel(RAIZ / p) for k, p in ANTES.items()}
dep = {k: ler_rel(RAIZ / p) for k, p in DEPOIS.items()}
perdas_base = ler_rel(RAIZ / "Letra B/RLIN_base.rel")["perdas_mw"]
perdas = lambda k, d: (d[k]["perdas_mw"] if d[k]["perdas_mw"] is not None else perdas_base)
resumo = []

# ---------------- 1) perfil antes x depois a 150% ----------------
Va, Vd = V(ant[150]), V(dep[150])
x = np.arange(1, 10); w = 0.38
fig, ax = plt.subplots(figsize=(3.5, 2.6))
ax.axhspan(0.95, 1.05, color="#efefef", zorder=0)
ax.bar(x - w/2, Va, w, color=COR_ANT, edgecolor="white", lw=1, label="Antes", zorder=2)
ax.bar(x + w/2, Vd, w, color=COR_DEP, edgecolor="white", lw=1, label="Depois", zorder=2)
for y, t in ((0.95, "0,95"), (1.05, "1,05")):
    ax.axhline(y, color=CINZA, lw=0.8, ls="--", zorder=1)
    ax.text(9.65, y, t, fontsize=7, color=CINZA, va="center", clip_on=False)
ax.set_ylim(0.75, 1.08); ax.set_xticks(x); ax.set_xlabel("Barra"); ax.set_ylabel("Tensão (pu)")
ax.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=8)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_f_perfil.{ext}", dpi=300)

# ---------------- 2) perfis em todos os patamares ----------------
CORES = ["#b5d0ef", "#7eabe3", "#4a86d4", "#2560ad", "#123d73"]; MARC = ["o", "s", "^", "D", "v"]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), sharey=True)
for axx, d, tit in ((axs[0], ant, "Antes (item d)"), (axs[1], dep, "Depois (estratégia da letra e)")):
    axx.axhspan(0.95, 1.05, color="#efefef", zorder=0)
    for y in (0.95, 1.05):
        axx.axhline(y, color=CINZA, lw=0.8, ls="--", zorder=1)
    for (k, cor, mk) in zip(sorted(d), CORES, MARC):
        axx.plot(x, V(d[k]), color=cor, lw=1.8, marker=mk, ms=4.5, mec="white", mew=0.8, label=f"{k}%", zorder=3)
    axx.set_title(tit, fontsize=9); axx.set_xticks(x); axx.set_xlabel("Barra")
    axx.grid(axis="y", color="#e5e5e5", lw=0.6); axx.set_axisbelow(True)
axs[0].set_ylabel("Tensão (pu)"); axs[0].set_ylim(0.78, 1.09)
for y, t in ((0.95, "0,95"), (1.05, "1,05")):
    axs[1].text(9.45, y, t, fontsize=7, color=CINZA, va="center", clip_on=False)
h, lb = axs[0].get_legend_handles_labels()
fig.legend(h, lb, ncol=5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.02), fontsize=8,
           title="Carga das barras 7, 8 e 9", title_fontsize=8)
fig.tight_layout(rect=(0, 0, 1, 0.86))
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_f_patamares.{ext}", dpi=300)

# ---------------- 3) curvas P-V (Fluxo de Potencia Continuado) ----------------
pv = {"antes": ler_plt(AQUI / "casos_anarede/PV_antes.plt"), "depois": ler_plt(AQUI / "casos_anarede/PV_depois.plt")}
ind = {}
fig, ax = plt.subplots(figsize=(3.5, 2.8))
for k, cor, rot in (("antes", COR_ANT, "Antes"), ("depois", COR_DEP, "Depois")):
    carga, v9 = pv[k]["V9"]; _, p1 = pv[k]["P1"]; _, q1 = pv[k]["Q1"]
    ax.plot(carga, v9, color=cor, lw=2, marker="o", ms=2.8, label=rot, zorder=3)
    ax.plot(carga[-1], v9[-1], "o", ms=7, color=cor, mec="white", mew=1.5, zorder=4)
    lam = carga[-1] / CARGA_BASE
    j = next((i for i, p in enumerate(p1) if p > 250), None)
    ind[k] = dict(carga0=carga[0], carga_max=carga[-1], lam_max=lam, v9_0=v9[0], v9_max=v9[-1],
                  q1_max=q1[-1], p1_max=p1[-1], carga_p250=(carga[j] if j is not None else None))
    ax.annotate(f"{carga[-1]:.1f} MW\n$\\lambda$ = {lam:.3f}".replace(".", ","), (carga[-1], v9[-1]),
                xytext=(6, 0), textcoords="offset points", ha="left", va="center", fontsize=7.5)
ax.axvline(1.5 * CARGA_BASE, color=CINZA, lw=0.8, ls="--")
ax.text(1.5 * CARGA_BASE - 3, 1.005, "150%", fontsize=7.5, color=CINZA, va="top", ha="right")
ax.axhline(0.95, color=CINZA, lw=0.6, ls=":")
ax.set_xlabel("Carga total das barras 7, 8 e 9 (MW)"); ax.set_ylabel("$V_9$ (pu)")
ax.set_ylim(0.84, 1.01); ax.set_xlim(220, 480); ax.legend(frameon=False, loc="upper right", fontsize=8)
ax.grid(color="#e5e5e5", lw=0.6); ax.set_axisbelow(True)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_f_pv.{ext}", dpi=300)

# ---------------- tabelas ----------------
lin = "\n".join(f"{b} & {vr(Va[b-1])} & {vr(Vd[b-1])} & {vr((Vd[b-1]-Va[b-1])*100, 1)} \\\\" for b in range(1, 10))
ia, idp = ind["antes"], ind["depois"]
marg_ant = (ia["lam_max"] - 1.5) / 1.5 * 100
marg_dep = (idp["carga_max"] / idp["carga0"] - 1) * 100
tab = rf"""\begin{{table}}[!t]
\centering
\caption{{Tensões nas barras no cenário de 150\% antes e depois da estratégia (GD de 100~MW na barra 9 e bancos de 30/20/30~Mvar nas barras 7/8/9), conforme os relatórios do ANAREDE.}}
\label{{tab:antes_depois_f}}
\begin{{tabular}}{{cccc}}
\hline
Barra & Antes$^{{*}}$ (pu) & Depois (pu) & $\Delta V$ (p.p.) \\
\hline
{lin}
\hline
\multicolumn{{4}}{{p{{0.9\columnwidth}}}}{{\footnotesize $^{{*}}$Resultado do item (d), sem limite de reativos; com o limite, o caso não converge.}}\\
\end{{tabular}}
\end{{table}}

\begin{{table}}[!t]
\centering
\caption{{Ponto de máximo carregamento obtido no fluxo de potência continuado do ANAREDE (cargas das barras 7, 8 e 9 com fator de potência constante).}}
\label{{tab:estabilidade_f}}
\begin{{tabular}}{{p{{4.3cm}}cc}}
\hline
Indicador & Antes & Depois \\
\hline
Carga inicial das barras 7--9 (MW) & {vr(ia['carga0'], 1)} & {vr(idp['carga0'], 1)} \\
Carga máxima das barras 7--9 (MW) & {vr(ia['carga_max'], 1)} & {vr(idp['carga_max'], 1)} \\
$\lambda_{{\max}}$ (em relação ao caso base) & {vr(ia['lam_max'])} & {vr(idp['lam_max'])} \\
Margem em relação ao cenário de 150\% (\%) & {vr(marg_ant, 1)} & {vr(marg_dep, 1)} \\
$V_9$ no ponto de máximo carregamento (pu) & {vr(ia['v9_max'])} & {vr(idp['v9_max'])} \\
$Q_{{G1}}$ no ponto de máximo carregamento (Mvar) & {vr(ia['q1_max'], 1)} & {vr(idp['q1_max'], 1)} \\
\hline
\end{{tabular}}
\end{{table}}
"""
(AQUI / "tabela_letra_f_latex.tex").write_text(tab, encoding="utf-8")

def faixa(v):
    mn, mx = v[2:].min(), v.max()
    t = f"{vr(mn)} / {vr(mx)}"
    return "\\textcolor{red}{" + t + "}" if (mn < 0.95 or mx > 1.05) else t
lp = "\n".join(f"{k}\\% & {faixa(V(ant[k]))} & {OPER[k].replace(',', '{,}')} & {faixa(V(dep[k]))} & "
               f"{vr(perdas(k, ant), 1)} $\\rightarrow$ {vr(perdas(k, dep), 1)} \\\\" for k in sorted(ant))
tabp = r"""% Requer \usepackage{xcolor} e \usepackage{graphicx} no preambulo.
\begin{table*}[!t]
\centering
\caption{Tensão mínima (barras PQ) e máxima em cada patamar de carga das barras 7, 8 e 9, antes e depois da estratégia, simulados no ANAREDE. Valores em vermelho violam a faixa de 0,95 a 1,05~pu.}
\label{tab:patamares_f}
\resizebox{\textwidth}{!}{%
\begin{tabular}{ccccc}
\hline
Carga & Antes: $V_{\min}$ / $V_{\max}$ (pu) & Operação (GD; bancos; tensão dos geradores) & Depois: $V_{\min}$ / $V_{\max}$ (pu) & Perdas (MW) \\
\hline
""" + lp + r"""
\hline
\multicolumn{5}{l}{\footnotesize Antes: relatórios do item (d); em 150\%, solução sem limite de reativos (com o limite, não há solução).}\\
\end{tabular}}
\end{table*}
"""
(AQUI / "tabela_letra_f_patamares_latex.tex").write_text(tabp, encoding="utf-8")

for k in sorted(ant):
    va, vd = V(ant[k]), V(dep[k])
    resumo.append(f"{k:3d}%  antes Vmin/Vmax={va[2:].min():.3f}/{va.max():.3f}  depois={vd[2:].min():.3f}/{vd.max():.3f}  "
                  f"Pg1 depois={dep[k]['barras'][1]['Pg']:.1f}  perdas {perdas(k, ant):.1f} -> {perdas(k, dep):.1f}")
for k, i in ind.items():
    resumo.append(f"P-V {k}: carga {i['carga0']:.1f} -> {i['carga_max']:.1f} MW, lambda_max={i['lam_max']:.4f}, "
                  f"V9 {i['v9_0']:.4f} -> {i['v9_max']:.4f}, QG1 final={i['q1_max']:.1f}, PG1 final={i['p1_max']:.1f}, "
                  f"PG1>250 a partir de {i['carga_p250']} MW")
resumo.append(f"margem antes (em relacao a 150%) = {marg_ant:.1f}% ; margem depois = {marg_dep:.1f}%")
(AQUI / "resumo_letra_f.txt").write_text("\n".join(resumo) + "\n", encoding="utf-8")
print("\n".join(resumo))
