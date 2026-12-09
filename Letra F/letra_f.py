"""Letra F - Perfil de tensao antes x depois e analise de estabilidade de tensao.

Gera:
  figuras/fig_letra_f_perfil.(pdf|png)  perfil de tensao nas 9 barras, antes x depois
  figuras/fig_letra_f_pv.(pdf|png)      curvas P-V da barra 9 (fator de carga das barras 7-9)
  figuras/fig_letra_f_qv.(pdf|png)      curvas Q-V da barra 9 no cenario de 150%
  tabela_letra_f.tex                     tensoes antes/depois e margens de carregamento

As curvas P-V sao tracadas por continuacao parametrizada pela tensao da barra 9
(permite passar pelo "nariz" da curva), respeitando o limite de reativos do Ger2
(96 Mvar); a barra de referencia (Ger1) nao e limitada, como no ANAREDE.

Executar a partir da pasta "Letra F" (depois de rodar a Letra E):  python letra_f.py
"""
from pathlib import Path
import json, sys
import numpy as np
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "Letra E"))
from fluxo_stb9 import ler_pwf, fluxo  # noqa: E402
from curvas_stb9 import pv_curve, qv_curve  # noqa: E402

FIG = AQUI / "figuras"; FIG.mkdir(exist_ok=True)
bars, lins = ler_pwf(AQUI.parent / "STB9_BASE.PWF")
E = json.load(open(AQUI.parent / "Letra E" / "resultados_letra_e.json"))

GD = {9: 100.0}; CAP = {7: 30.0, 8: 20.0, 9: 30.0}; LAM_OP = 1.5
COR_ANT, COR_DEP, TXT2 = "#257de0", "#f47230", "#666666"
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False})

# ---------------- 1) perfil de tensao antes x depois ----------------
Va, Vd = np.array(E["V_antes"]), np.array(E["V_depois"])
x = np.arange(1, 10); w = 0.38
fig, ax = plt.subplots(figsize=(3.5, 2.6))
ax.axhspan(0.95, 1.05, color="#efefef", zorder=0)
ax.bar(x - w/2, Va, w, color=COR_ANT, label="Antes", edgecolor="white", lw=1, zorder=2)
ax.bar(x + w/2, Vd, w, color=COR_DEP, label="Depois", edgecolor="white", lw=1, zorder=2)
for y in (0.95, 1.05):
    ax.axhline(y, color=TXT2, lw=0.8, ls="--", zorder=1)
ax.text(9.65, 1.05, "1,05", fontsize=7, color=TXT2, ha="left", va="center", clip_on=False)
ax.text(9.65, 0.95, "0,95", fontsize=7, color=TXT2, ha="left", va="center", clip_on=False)
ax.set_ylim(0.75, 1.08); ax.set_xticks(x); ax.set_xlabel("Barra"); ax.set_ylabel("Tensão (pu)")
ax.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=8)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_f_perfil.{ext}", dpi=300)

# ---------------- 2) curvas P-V ----------------
grade = np.arange(1.08, 0.44, -0.0025)
pv = {"antes": pv_curve(bars, lins, Vgrid=grade),
      "depois": pv_curve(bars, lins, shunt=CAP, extra_P=GD, Vgrid=grade)}
carga_base = sum(bars[b]["Pl"] for b in (7, 8, 9))  # 233 MW
res = {}
fig, ax = plt.subplots(figsize=(3.5, 2.8))
for k, cor, rot in (("antes", COR_ANT, "Antes"), ("depois", COR_DEP, "Depois")):
    lam = np.array([p["lam"] for p in pv[k]]); v9 = np.array([p["V9"] for p in pv[k]])
    i = int(np.argmax(lam)); res[k] = dict(lam_max=float(lam[i]), V9_nariz=float(v9[i]))
    ax.plot(lam * carga_base, v9, color=cor, lw=2, label=rot)
    ax.plot(lam[i] * carga_base, v9[i], "o", ms=6, color=cor, mec="white", mew=1.5, zorder=3)
    # ponto em que o Ger1 (barra de referencia, sem limite no fluxo) atinge Pmax = 250 MW (bissecao em lambda)
    kw = {} if k == "antes" else dict(shunt=CAP, extra_P=GD)
    pg1 = lambda L: fluxo(bars, lins, fc={7: L, 8: L, 9: L}, qlim=True, **kw)
    lo, hi = 1.0, float(lam[i]) - 1e-3
    for _ in range(40):
        mid = (lo + hi) / 2
        r_mid = pg1(mid)
        if r_mid is not None and r_mid["Pg"][0] < 250:
            lo = mid
        else:
            hi = mid
    r_250 = pg1(lo)
    res[k]["lam_P250"] = lo
    ax.plot(lo * carga_base, r_250["V"][8], marker="x", ms=7, mew=2, color="#191919", zorder=4)
    ax.annotate(f"$\\lambda_{{max}}$ = {lam[i]:.2f}".replace(".", ","), (lam[i] * carga_base, v9[i]),
                xytext=(-8, -12), textcoords="offset points", ha="right", va="center", fontsize=7.5,
                color="#191919", bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
ax.axvline(LAM_OP * carga_base, color=TXT2, lw=0.8, ls="--")
ax.text(LAM_OP * carga_base + 3, 1.06, "150%", fontsize=7.5, color=TXT2, va="top")
ax.axhline(0.95, color=TXT2, lw=0.6, ls=":")
ax.set_xlabel("Carga total das barras 7, 8 e 9 (MW)"); ax.set_ylabel("$V_9$ (pu)")
ax.set_ylim(0.45, 1.1)
ax.plot([], [], "x", color="#191919", mew=2, label="Ger1 = 250 MW")
ax.legend(frameon=False, loc="lower left", fontsize=8)
ax.grid(color="#e5e5e5", lw=0.6); ax.set_axisbelow(True)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_f_pv.{ext}", dpi=300)

# ---------------- 3) curvas Q-V na barra 9 (cenario 150%) ----------------
gq = np.arange(1.10, 0.55, -0.005)
qv = {"antes": qv_curve(bars, lins, lam=LAM_OP, Vgrid=gq),
      "depois": qv_curve(bars, lins, lam=LAM_OP, shunt=CAP, extra_P=GD, Vgrid=gq)}
fig, ax = plt.subplots(figsize=(3.5, 2.6))
for k, cor, rot in (("antes", COR_ANT, "Antes"), ("depois", COR_DEP, "Depois")):
    v = np.array([q["V9"] for q in qv[k]]); qc = np.array([q["Qc"] for q in qv[k]])
    i = int(np.argmin(qc)); res[k].update(Qc_min=float(qc[i]), V9_Qmin=float(v[i]))
    ax.plot(v, qc, color=cor, lw=2, label=rot)
    ax.plot(v[i], qc[i], "o", ms=6, color=cor, mec="white", mew=1.5, zorder=3)
    ax.annotate(f"{qc[i]:+.1f} Mvar".replace(".", ","), (v[i], qc[i]), xytext=(0, 7),
                textcoords="offset points", ha="center", va="bottom", fontsize=7.5)
ax.axhline(0, color="#191919", lw=0.8)
ax.set_xlabel("$V_9$ (pu)"); ax.set_ylabel("$Q$ do compensador fictício (Mvar)"); ax.set_ylim(-120, 200)
ax.legend(frameon=False, loc="upper left", fontsize=8)
ax.grid(color="#e5e5e5", lw=0.6); ax.set_axisbelow(True)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_f_qv.{ext}", dpi=300)

# ---------------- margens e tabela ----------------
for k in res:
    res[k]["margem_150"] = (res[k]["lam_max"] - LAM_OP) / LAM_OP * 100
res["antes"]["margem_100"] = (res["antes"]["lam_max"] - 1.0) * 100
for k, r in res.items():
    print(k, {a: round(b, 3) for a, b in r.items()})

fmt = lambda v, d=3: f"{v:.{d}f}".replace(".", "{,}")
linhas = "\n".join(f"{b} & {fmt(Va[b-1])} & {fmt(Vd[b-1])} & {fmt((Vd[b-1]-Va[b-1])*100, 1)} \\\\"
                   for b in range(1, 10))
tex = rf"""\begin{{table}}[!t]
\centering
\caption{{Tensões nas barras no cenário de 150\% antes e depois da mitigação (GD de 100~MW na barra 9 e bancos de 30/20/30~Mvar nas barras 7/8/9).}}
\label{{tab:antes_depois_f}}
\begin{{tabular}}{{cccc}}
\hline
Barra & Antes$^{{*}}$ (pu) & Depois (pu) & $\Delta V$ (p.p.) \\
\hline
{linhas}
\hline
\multicolumn{{4}}{{p{{0.9\columnwidth}}}}{{\footnotesize $^{{*}}$Solução do ANAREDE sem limite de reativos (com o limite, não há solução).}}\\
\end{{tabular}}
\end{{table}}

\begin{{table}}[!t]
\centering
\caption{{Indicadores de estabilidade de tensão (barra 9, cargas das barras 7--9 escalonadas).}}
\label{{tab:estabilidade_f}}
\begin{{tabular}}{{p{{4.3cm}}cc}}
\hline
Indicador & Antes & Depois \\
\hline
$\lambda_{{\max}}$ (ponto de máximo carregamento) & {fmt(res['antes']['lam_max'], 3)} & {fmt(res['depois']['lam_max'], 3)} \\
$V_9$ no ponto de máximo carregamento (pu) & {fmt(res['antes']['V9_nariz'])} & {fmt(res['depois']['V9_nariz'])} \\
Margem em relação ao cenário de 150\% (\%) & {fmt(res['antes']['margem_150'], 1)} & {fmt(res['depois']['margem_150'], 1)} \\
$\lambda$ em que o Ger1 atinge 250~MW & {fmt(res['antes']['lam_P250'], 2)} & {fmt(res['depois']['lam_P250'], 2)} \\
Mínimo da curva $Q$--$V$ em 150\% (Mvar) & {fmt(res['antes']['Qc_min'], 1)} & {fmt(res['depois']['Qc_min'], 1)} \\
\hline
\end{{tabular}}
\end{{table}}
"""
(AQUI / "tabela_letra_f.tex").write_text(tex, encoding="utf-8")
json.dump(res, open(AQUI / "resultados_letra_f.json", "w"), indent=1)
