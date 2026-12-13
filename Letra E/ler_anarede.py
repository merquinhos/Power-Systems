"""Leitura dos relatorios (.rel) e das curvas (.plt) gerados pelo ANAREDE.

Nao faz nenhum calculo de fluxo de carga: apenas le os numeros que o ANAREDE
escreveu, para montar tabelas e figuras do artigo.
"""
import re
from pathlib import Path

_BARRA = re.compile(r"^\s+(\d+)\s+Bar-\d+(?:\s+\S+)?\s+(-?\d)\s+([\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)"
                    r"\s+-?[\d.]+\s+-?[\d.]+\s+(-?[\d.]+)\s+(-?[\d.]+)\s+-?[\d.]+\s+-?[\d.]+\s+(-?[\d.]+)")
_CAB_BARRA = re.compile(r"^\s+(\d+)\s+\d+\s+-?\d\s+[\d.]+\s")
_CIRC = re.compile(r"^\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+(?:\w+\s+)?([\d.]+)%\s+(\d+)\s+Bar-\S+(?:\s\S+)?\s+(\d)\s+"
                   r"(-?[\d.]+)\s+(-?[\d.]+)\s+([\d.]+)(.*)$")


def ler_rel(caminho):
    """Retorna dict com: convergiu (bool), opcoes (str), barras {n: dict}, circuitos {(de,para,nc): dict},
    perdas_mw (float ou None)."""
    texto = Path(caminho).read_text(encoding="latin-1")
    linhas = texto.splitlines()
    res = dict(convergiu=("NAO CONVERGENTE" not in texto and "DIVERGENTE" not in texto),
               opcoes="", barras={}, circuitos={}, perdas_mw=None)
    m = re.search(r"OPCOES ATIVADAS:\s*(.*)", texto, re.I)
    if m:
        res["opcoes"] = m.group(1).strip()
    atual = None
    for i, l in enumerate(linhas):
        mb = _BARRA.match(l)
        if mb and int(mb.group(1)) not in res["barras"]:
            n = int(mb.group(1))
            res["barras"][n] = dict(V=float(mb.group(3)), ang=float(mb.group(4)), Pg=float(mb.group(5)),
                                    Qg=float(mb.group(6)), Pl=float(mb.group(7)), Ql=float(mb.group(8)),
                                    Sh=float(mb.group(9)))
            continue
        mc = _CAB_BARRA.match(l)
        if mc and "Bar-" not in l:
            atual = int(mc.group(1))
            continue
        mf = _CIRC.match(l)
        if mf and atual is not None:
            para, nc = int(mf.group(2)), int(mf.group(3))
            # colunas finais: [TAP DEFAS TIE] PERDA_ATIVA(MW) PERDA_REATIVA(Mvar)
            nums = [t for t in mf.group(7).split() if re.fullmatch(r"-?\d+\.\d+", t)]
            perda = float(nums[-2]) if len(nums) >= 2 else 0.0
            perda_q = float(nums[-1]) if nums else 0.0
            res["circuitos"][(atual, para, nc)] = dict(carr=float(mf.group(1)), P=float(mf.group(4)),
                                                       Q=float(mf.group(5)), S=float(mf.group(6)),
                                                       perda=perda, perda_q=perda_q)
        if "PERDAS" in l and "GERACAO" in l:
            for k in range(i + 1, min(i + 12, len(linhas))):
                nums = re.findall(r"-?\d+\.\d+", linhas[k])
                if len(nums) == 8:
                    res["perdas_mw"] = float(nums[7])
                    break
    return res


def carregamento(res, a, b, nc=1):
    """Maior carregamento (% de Cn) do circuito a-b visto dos dois terminais."""
    v = [res["circuitos"][k]["carr"] for k in ((a, b, nc), (b, a, nc)) if k in res["circuitos"]]
    return max(v) if v else None


def ler_plt(caminho):
    """Curva do Fluxo de Potencia Continuado: {rotulo: (lista_x, lista_y)}; x = carga das barras (MW)."""
    linhas = Path(caminho).read_text(encoding="latin-1").splitlines()
    curvas, i = {}, 0
    while i < len(linhas):
        l = linhas[i].strip()
        m = re.match(r"^([VPQ]),\s+(\d+)\s+(.*)$", l)
        if m:
            rot = f"{m.group(1)}{int(m.group(2))}"
            xs, ys = [], []
            i += 1
            while i < len(linhas):
                nums = linhas[i].split()
                if len(nums) == 2 and all(re.fullmatch(r"-?[\d.]+", x) for x in nums):
                    xs.append(float(nums[0])); ys.append(float(nums[1])); i += 1
                else:
                    break
            curvas[rot] = (xs, ys)
            continue
        i += 1
    return curvas
