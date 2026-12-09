"""Letra E - Estrategia de melhoria do perfil de tensao no pior cenario (ALL_150).

O que este script faz:
  1. Roda o ALL_150 sem e com limite de reativos do Ger2 (mostra que, com o
     limite, o caso nao tem solucao: colapso de tensao).
  2. Compara alternativas de mitigacao (capacitores, nova LT, GD e combinacoes).
  3. Gera os arquivos .PWF para o ANAREDE:
        STB9_ALL150.PWF            (pior cenario, antes)
        STB9_ALL150_MITIGADO.PWF   (GD 100 MW na barra 9 + bancos 30/20/30 Mvar)
  4. Gera a tabela LaTeX das alternativas e a figura de carregamentos.

Executar a partir da pasta "Letra E":  python letra_e.py
"""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from fluxo_stb9 import ler_pwf, fluxo

AQUI = Path(__file__).resolve().parent
PWF = AQUI.parent / "STB9_BASE.PWF"
FIG = AQUI / "figuras"; FIG.mkdir(exist_ok=True)

FC = {7: 1.5, 8: 1.5, 9: 1.5}
GD = {9: 100.0}                     # MW, fator de potencia unitario
CAP = {7: 30.0, 8: 20.0, 9: 30.0}   # Mvar nominais (a 1 pu)

bars, lins = ler_pwf(PWF)


def nova_lt(de, para, R, X, B):
    return lins + [dict(de=de, para=para, R=R/100, X=X/100, B=B/100, tap=1.0, Cn=200, Ce=220)]


ALTERNATIVAS = [
    ("Sem mitigação (ANAREDE, sem limite de $Q$)", dict(lins=lins, kw=dict(qlim=False))),
    ("Sem mitigação (com limite de $Q$ do Ger2)", dict(lins=lins, kw=dict(qlim=True))),
    ("Capacitores 30/20/30 Mvar (B7/B8/B9)", dict(lins=lins, kw=dict(qlim=True, shunt=CAP))),
    ("Capacitores 50/40/60 Mvar (B7/B8/B9)", dict(lins=lins, kw=dict(qlim=True, shunt={7: 50, 8: 40, 9: 60}))),
    ("2º circuito LT 3--8", dict(lins=nova_lt(3, 8, 1.0, 8.5, 17.6), kw=dict(qlim=True))),
    ("2º circuito LT 3--8 + cap. 40/30/50 Mvar", dict(lins=nova_lt(3, 8, 1.0, 8.5, 17.6),
                                                     kw=dict(qlim=True, shunt={7: 40, 8: 30, 9: 50}))),
    ("GD 100 MW na B9", dict(lins=lins, kw=dict(qlim=True, extra_P=GD))),
    ("\\textbf{GD 100 MW na B9 + cap. 30/20/30 Mvar}", dict(lins=lins, kw=dict(qlim=True, extra_P=GD, shunt=CAP))),
]


def avalia(r):
    if r is None:
        return None
    carr = {f"{f['de']}-{f['para']}": f["carr"] for f in r["fl"]}
    pq = r["V"][2:]
    return dict(Vmin=float(pq.min()), bmin=int(np.argmin(pq)) + 3, Vmax=float(r["V"].max()),
                Pg1=float(r["Pg"][0]), Qg1=float(r["Qg"][0]), Qg2=float(r["Qg"][1]),
                perdas=float(r["perdas"].real), carr13=carr["1-3"], carr38=carr["3-8"],
                nviol=int(np.sum((pq < 0.95) | (pq > 1.05))))


linhas_tex, resultados = [], {}
print(f"{'Alternativa':52s} Vmin    Pg1   Qg1   Qg2  Perdas  T1-3   LT3-8")
for nome, a in ALTERNATIVAS:
    r = fluxo(bars, a["lins"], fc=FC, **a["kw"])
    m = avalia(r)
    resultados[nome] = m
    limpo = nome.replace("\\textbf{", "").replace("}", "").replace("$", "").replace("--", "-")
    if m is None:
        print(f"{limpo:52s} NAO CONVERGE (colapso de tensao)")
        linhas_tex.append(f"{nome} & \\multicolumn{{6}}{{c}}{{sem solução (colapso de tensão)}} \\\\")
        continue
    print(f"{limpo:52s} {m['Vmin']:.3f} {m['Pg1']:6.1f} {m['Qg1']:5.1f} {m['Qg2']:5.1f} "
          f"{m['perdas']:6.2f} {m['carr13']:5.1f}% {m['carr38']:5.1f}%")
    def ok(cond, txt):
        return "\\textcolor{red}{" + txt + "}" if cond else txt
    vr = lambda v: v.replace(".", "{,}")  # virgula decimal
    vmin = vr("%.3f" % m["Vmin"]); pg1 = "%.0f" % m["Pg1"]; qg = "%.0f/%.0f" % (m["Qg1"], m["Qg2"])
    c13 = vr("%.1f" % m["carr13"]); c38 = vr("%.1f" % m["carr38"])
    linhas_tex.append(
        nome + " & " + ok(m["Vmin"] < 0.95, vmin) + " (B%d)" % m["bmin"] + " & "
        + ok(m["Pg1"] > 250, pg1) + " & " + ok(m["Qg1"] > 122 or m["Qg2"] > 96.01, qg) + " & "
        + vr("%.1f" % m["perdas"]) + " & " + ok(m["carr13"] > 100, c13) + " & "
        + ok(m["carr38"] > 100, c38) + " \\\\")

# ---------------- tabela LaTeX ----------------
tex = r"""% Requer \usepackage{xcolor} no preambulo.
\begin{table*}[!t]
\centering
\caption{Alternativas de melhoria do perfil de tensão no cenário com as cargas das barras 7, 8 e 9 em 150\%. Valores em vermelho violam limites.}
\label{tab:alternativas_e}
\resizebox{\textwidth}{!}{%
\begin{tabular}{lcccccc}
\hline
Alternativa & $V_{\min}$ PQ (pu) & $P_{G1}$ (MW) & $Q_{G1}/Q_{G2}$ (Mvar) & Perdas (MW) & Trafo 1--3 (\%) & LT 3--8 (\%) \\
\hline
""" + "\n".join(linhas_tex) + r"""
\hline
\multicolumn{7}{l}{\footnotesize Limites: $0{,}95 \le V \le 1{,}05$ pu; $P_{G1} \le 250$ MW; $|Q_{G1}| \le 122$ Mvar; $|Q_{G2}| \le 96$ Mvar; carregamento $\le 100\%$ de $C_n$.}\\
\end{tabular}}
\end{table*}
"""
(AQUI / "tabela_alternativas_letra_e.tex").write_text(tex, encoding="utf-8")

# ---------------- caso final detalhado ----------------
r_ant = fluxo(bars, lins, fc=FC, qlim=False)
r_dep = fluxo(bars, lins, fc=FC, qlim=True, extra_P=GD, shunt=CAP)

print("\nCaso mitigado - tensoes:", np.round(r_dep["V"], 3))
print("Caso mitigado - angulos:", np.round(r_dep["th"], 1))
print("\nCircuito  P(MW)   Q(Mvar)  Perda(MW)  Carr.antes  Carr.depois")
for fa, fd in zip(r_ant["fl"], r_dep["fl"]):
    print(f"{fd['de']}-{fd['para']:<6d} {fd['Skm'].real:7.1f} {fd['Skm'].imag:8.1f} {fd['perda'].real:9.2f}"
          f" {fa['carr']:10.1f}% {fd['carr']:10.1f}%")

# verificacao de manobra (observacao viii do Adendo I: variacao <= 10%)
print("\nRetirada de um banco por vez (criterio: variacao de tensao <= 10%):")
manobra = {}
for k in CAP:
    c = dict(CAP); c.pop(k)
    r2 = fluxo(bars, lins, fc=FC, qlim=True, extra_P=GD, shunt=c)
    dv = float(np.max(np.abs(r2["V"] - r_dep["V"]) / r_dep["V"]) * 100)
    manobra[k] = dv
    print(f"  banco da barra {k}: dV max = {dv:.2f}%  (Vmin = {r2['V'].min():.3f} pu)")

# contingencia: saida da GD com bancos em operacao
r_sem_gd = fluxo(bars, lins, fc=FC, qlim=True, shunt=CAP)
print(f"\nSaida da GD (bancos ligados): Vmin = {r_sem_gd['V'].min():.3f} pu, Pg1 = {r_sem_gd['Pg'][0]:.0f} MW")

# carga leve: bancos precisam ser manobraveis
print("\nCarga leve (cargas 7, 8 e 9 em 25%):")
for nome, kw in [("bancos desligados", {}), ("bancos ligados", dict(shunt=CAP))]:
    rr = fluxo(bars, lins, fc={7: .25, 8: .25, 9: .25}, qlim=True, **kw)
    print(f"  {nome:18s} Vmax = {rr['V'].max():.3f} pu")

json.dump(dict(V_antes=r_ant["V"].tolist(), V_depois=r_dep["V"].tolist(),
               V_so_caps=fluxo(bars, lins, fc=FC, qlim=True, shunt=CAP)["V"].tolist(),
               carr_antes={f"{f['de']}-{f['para']}": f["carr"] for f in r_ant["fl"]},
               carr_depois={f"{f['de']}-{f['para']}": f["carr"] for f in r_dep["fl"]},
               perdas_antes={f"{f['de']}-{f['para']}": f["perda"].real for f in r_ant["fl"]},
               perdas_depois={f"{f['de']}-{f['para']}": f["perda"].real for f in r_dep["fl"]},
               manobra=manobra),
          open(AQUI / "resultados_letra_e.json", "w"), indent=1)

# ---------------- figura: carregamento e perdas antes x depois ----------------
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False})
COR_ANT, COR_DEP = "#257de0", "#f47230"
circ = [f"{f['de']}-{f['para']}" for f in r_dep["fl"]]
x = np.arange(len(circ)); w = 0.38
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.0, 4.6), sharex=True)
a1.bar(x - w/2, [f["carr"] for f in r_ant["fl"]], w, color=COR_ANT, label="Antes (ALL_150)", edgecolor="white", linewidth=1)
a1.bar(x + w/2, [f["carr"] for f in r_dep["fl"]], w, color=COR_DEP, label="Depois (GD + capacitores)", edgecolor="white", linewidth=1)
a1.axhline(100, color="#666666", lw=1, ls="--"); a1.text(len(x) - 0.5, 102, "Capacidade normal $C_n$", ha="right", va="bottom", fontsize=8, color="#666666")
a1.set_ylabel("Carregamento (% de $C_n$)"); a1.legend(frameon=False, loc="upper center", ncol=2)
a1.set_ylim(0, 150); a1.grid(axis="y", color="#e5e5e5", lw=0.6); a1.set_axisbelow(True)
a2.bar(x - w/2, [f["perda"].real for f in r_ant["fl"]], w, color=COR_ANT, edgecolor="white", linewidth=1)
a2.bar(x + w/2, [f["perda"].real for f in r_dep["fl"]], w, color=COR_DEP, edgecolor="white", linewidth=1)
a2.set_ylabel("Perdas ativas (MW)"); a2.set_xticks(x, circ); a2.set_xlabel("Circuito (de-para)")
a2.grid(axis="y", color="#e5e5e5", lw=0.6); a2.set_axisbelow(True)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(FIG / f"fig_letra_e_carregamento.{ext}", dpi=300)


# ---------------- arquivos .PWF ----------------
def _campo(v, w=5):
    """Formata numero no estilo do ANAREDE (ex.: 102.  67.5  112.5) em w colunas."""
    t = f"{v:.1f}"
    t = t[:-1] if t.endswith(".0") else t
    if len(t) > w:
        t = f"{v:.0f}."
    return t.rjust(w)


def put(txt, a, b, v):
    return txt[:a] + _campo(v, b - a) + txt[b:]


def grava_pwf(destino, titulo, fc, gd=None, cap=None):
    bruto = PWF.read_bytes().decode("latin-1")
    eol = "\r\n" if "\r\n" in bruto else "\n"
    linhas = bruto.splitlines()
    out, sec = [], None
    for i, l in enumerate(linhas):
        s = l.strip()
        if s in ("TITU", "DBAR", "DLIN", "DGER"):
            sec = s
        elif s == "99999":
            sec = None
        if sec == "TITU" and s != "TITU" and not l.startswith("("):
            l = titulo.ljust(80)[:80]
        if sec == "DBAR" and l[:5].strip().isdigit():
            n = int(l[:5]); orig = len(l); l = l.ljust(max(orig, 80))
            if n in fc:
                l = put(l, 58, 63, bars[n]["Pl"] * fc[n]); l = put(l, 63, 68, bars[n]["Ql"] * fc[n])
            if gd and n in gd:
                l = put(l, 32, 37, gd[n])
            if cap and n in cap:
                l = put(l, 68, 73, cap[n])
            l = l[:max(orig, 73)].ljust(orig)
        out.append(l)
    destino.write_bytes((eol.join(out) + eol).encode("latin-1"))


grava_pwf(AQUI / "STB9_ALL150.PWF", "STB-9 - CARGAS 7, 8 E 9 EM 150% (PIOR CENARIO, SEM MITIGACAO)", FC)
grava_pwf(AQUI / "STB9_ALL150_MITIGADO.PWF", "STB-9 - 150% + GD 100 MW NA BARRA 9 + CAPACITORES 30/20/30 MVAR", FC, GD, CAP)

# confere: os .PWF gerados, lidos de volta, reproduzem os resultados
for nome, kw in [("STB9_ALL150.PWF", dict(qlim=False)), ("STB9_ALL150_MITIGADO.PWF", dict(qlim=True))]:
    b2, l2 = ler_pwf(AQUI / nome)
    ep = {n: b2[n]["Pg"] for n in b2 if b2[n]["tipo"] == 0}
    sh = {n: b2[n]["Sh"] for n in b2}
    rr = fluxo(b2, l2, extra_P=ep, shunt=sh, **kw)
    print(f"Conferencia {nome}: V = {np.round(rr['V'], 3)}")
