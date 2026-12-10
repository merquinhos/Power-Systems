"""Letra E - Tabela e figura a partir dos relatorios do ANAREDE (nenhum calculo de fluxo aqui).

Entradas (todas geradas pelo ANAREDE, opcoes NEWT + QLIM):
  ../Letra D/cenarios/ALL/ALL_150.rel            pior cenario (rodado pelo grupo no item d, sem QLIM)
  ALL_150_QLIM_nao_convergente.rel               pior cenario com QLIM -> nao converge
  casos_anarede/E1_ALL150_capacitores.rel        alternativa 1: capacitores 30/20/30 Mvar
  casos_anarede/E2_ALL150_nova_LT_3_8.rel        alternativa 2a: 2o circuito LT 3-8 -> diverge
  casos_anarede/E3_ALL150_GD.rel                 alternativa 3: GD 100 MW na barra 9
  casos_anarede/E4_ALL150_nova_LT_3_9.rel        alternativa 2b: nova LT 3-9
  RBAR_RLIN_ALL150_MITIGADO.rel                  estrategia adotada: GD 100 MW + capacitores 30/20/30

Saidas: tabela_alternativas_letra_e_latex.tex, figuras/fig_letra_e_carregamento.(pdf|png), resumo_letra_e.txt
Executar a partir da pasta "Letra E":  python resultados_letra_e.py
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from ler_anarede import ler_rel, carregamento

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"; FIG.mkdir(exist_ok=True)

CASOS = [
    ("Sem mitigação (sem limite de $Q$)$^{*}$", AQUI.parent / "Letra D/cenarios/ALL/ALL_150.rel"),
    ("Sem mitigação (com limite de $Q$)", AQUI / "ALL_150_QLIM_nao_convergente.rel"),
    ("Capacitores 30/20/30 Mvar (B7/B8/B9)", AQUI / "casos_anarede/E1_ALL150_capacitores.rel"),
    ("2º circuito da LT 3--8", AQUI / "casos_anarede/E2_ALL150_nova_LT_3_8.rel"),
    ("Nova LT 3--9", AQUI / "casos_anarede/E4_ALL150_nova_LT_3_9.rel"),
    ("GD de 100 MW na barra 9", AQUI / "casos_anarede/E3_ALL150_GD.rel"),
    ("\\textbf{GD 100 MW + capacitores 30/20/30 Mvar}", AQUI / "RBAR_RLIN_ALL150_MITIGADO.rel"),
]

vr = lambda x, d: f"{x:.{d}f}".replace(".", "{,}")
red = lambda cond, t: "\\textcolor{red}{" + t + "}" if cond else t

linhas, resumo = [], []
for nome, arq in CASOS:
    r = ler_rel(arq)
    limpo = nome.replace("\\textbf{", "").replace("}", "").replace("$", "").replace("^{*}", "").replace("--", "-")
    if not r["convergiu"] or len(r["barras"]) < 9:
        linhas.append(f"{nome} & \\multicolumn{{6}}{{c}}{{não converge (sem ponto de operação)}} \\\\")
        resumo.append(f"{limpo:45s} NAO CONVERGE ({r['opcoes']})")
        continue
    V = np.array([r["barras"][b]["V"] for b in range(3, 10)])
    bmin = int(np.argmin(V)) + 3
    pg1, qg1, qg2 = r["barras"][1]["Pg"], r["barras"][1]["Qg"], r["barras"][2]["Qg"]
    c13, c38 = carregamento(r, 1, 3), carregamento(r, 3, 8)
    linhas.append(f"{nome} & {red(V.min() < 0.95, vr(V.min(), 3))} (B{bmin}) & {red(pg1 > 250, vr(pg1, 1))} & "
                  f"{red(qg1 > 122 or qg2 > 96, vr(qg1, 1) + ' / ' + vr(qg2, 1))} & {vr(r['perdas_mw'], 1)} & "
                  f"{red(c13 > 100, vr(c13, 1))} & {red(c38 > 100, vr(c38, 1))} \\\\")
    resumo.append(f"{limpo:45s} Vmin={V.min():.3f} (B{bmin})  Pg1={pg1:.1f}  Qg1={qg1:.1f}  Qg2={qg2:.1f}  "
                  f"perdas={r['perdas_mw']:.1f}  T1-3={c13:.1f}%  LT3-8={c38:.1f}%")

tex = r"""% Requer \usepackage{xcolor} e \usepackage{graphicx} no preambulo.
\begin{table*}[!t]
\centering
\caption{Alternativas para o cenário com as cargas das barras 7, 8 e 9 em 150\%, simuladas no ANAREDE (Newton-Raphson com limite de geração reativa). Valores em vermelho violam limites.}
\label{tab:alternativas_e}
\resizebox{\textwidth}{!}{%
\begin{tabular}{lcccccc}
\hline
Alternativa & $V_{\min}$ PQ (pu) & $P_{G1}$ (MW) & $Q_{G1}$ / $Q_{G2}$ (Mvar) & Perdas (MW) & Trafo 1--3 (\%) & LT 3--8 (\%) \\
\hline
""" + "\n".join(linhas) + r"""
\hline
\multicolumn{7}{l}{\footnotesize Limites: $0{,}95 \le V \le 1{,}05$~pu; $P_{G1} \le 250$~MW; $Q_{G1} \le 122$~Mvar; $Q_{G2} \le 96$~Mvar; carregamento $\le 100\%$ da capacidade normal.}\\
\multicolumn{7}{l}{\footnotesize $^{*}$Resultado do item (d), obtido sem a opção QLIM; não representa um ponto de operação viável.}\\
\end{tabular}}
\end{table*}
"""
(AQUI / "tabela_alternativas_letra_e_latex.tex").write_text(tex, encoding="utf-8")
(AQUI / "resumo_letra_e.txt").write_text("\n".join(resumo) + "\n", encoding="utf-8")
print("\n".join(resumo))

# ---------------- figura: carregamento e perdas por circuito, antes x depois ----------------
ant = ler_rel(AQUI.parent / "Letra D/cenarios/ALL/ALL_150.rel")
dep = ler_rel(AQUI / "RBAR_RLIN_ALL150_MITIGADO.rel")
circ = [(1, 3), (2, 4), (3, 5), (3, 8), (4, 6), (4, 7), (5, 7), (6, 8), (7, 9), (8, 9)]
rot = [f"{a}-{b}" for a, b in circ]
perda = lambda r, a, b: (r["circuitos"].get((a, b, 1), {}).get("perda", 0.0)
                         if (a, b, 1) in r["circuitos"] else r["circuitos"].get((b, a, 1), {}).get("perda", 0.0))
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
COR_ANT, COR_DEP = "#257de0", "#f47230"
x = np.arange(len(circ)); w = 0.38
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.0, 4.6), sharex=True)
a1.bar(x - w/2, [carregamento(ant, a, b) for a, b in circ], w, color=COR_ANT, edgecolor="white", lw=1, label="Antes (150%, item d)")
a1.bar(x + w/2, [carregamento(dep, a, b) for a, b in circ], w, color=COR_DEP, edgecolor="white", lw=1, label="Depois (GD + capacitores)")
a1.axhline(100, color="#666666", lw=1, ls="--")
a1.text(len(x) - 0.5, 102, "Capacidade normal", ha="right", va="bottom", fontsize=8, color="#666666")
a1.set_ylabel("Carregamento (%)"); a1.set_ylim(0, 150); a1.legend(frameon=False, loc="upper center", ncol=2)
a1.grid(axis="y", color="#e5e5e5", lw=0.6); a1.set_axisbelow(True)
a2.bar(x - w/2, [perda(ant, a, b) for a, b in circ], w, color=COR_ANT, edgecolor="white", lw=1)
a2.bar(x + w/2, [perda(dep, a, b) for a, b in circ], w, color=COR_DEP, edgecolor="white", lw=1)
a2.set_ylabel("Perdas ativas (MW)"); a2.set_xticks(x, rot); a2.set_xlabel("Circuito (de-para)")
a2.grid(axis="y", color="#e5e5e5", lw=0.6); a2.set_axisbelow(True)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_e_carregamento.{ext}", dpi=300)
