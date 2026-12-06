"""Montagem da Matriz Admitância de Barra (Ybus) do STB-9 a partir do arquivo .pwf."""

from pathlib import Path
import sys
import numpy as np


def _float_campo(linha: str, ini: int, fim: int, padrao: float = 0.0) -> float:
    """Extrai campo numérico de largura fixa de um cartão ANAREDE."""
    trecho = linha[ini:fim].strip()
    return float(trecho) if trecho else padrao


def ler_pwf_rede(caminho_pwf: Path) -> tuple[float, list[dict], list[dict]]:
    """Lê potência base (DCTE), barras (DBAR) e circuitos (DLIN) de um arquivo .pwf."""
    linhas = caminho_pwf.read_text(encoding="latin-1").splitlines()
    bloco = None
    sbase = 100.0
    barras: list[dict] = []
    ramos: list[dict] = []

    for linha in linhas:
        tag = linha[:4].strip()
        if tag in {"DCTE", "DBAR", "DLIN", "DARE", "DGLT", "DGBT", "DGER", "EXLF", "FIM"}:
            bloco = tag
            continue
        if linha.startswith("99999"):
            bloco = None
            continue
        if not linha.strip() or linha.lstrip().startswith("("):
            continue

        if bloco == "DCTE" and "BASE" in linha:
            partes = linha.split()
            for idx, token in enumerate(partes[:-1]):
                if token == "BASE":
                    sbase = float(partes[idx + 1])
                    break
        elif bloco == "DBAR":
            estado = linha[6:7] if len(linha) > 6 else "L"
            if estado == "D":
                continue
            barras.append({
                "num": int(linha[0:5]),
                "nome": linha[10:22].strip(),
                "shunt_mvar": _float_campo(linha, 68, 73, 0.0),
            })
        elif bloco == "DLIN":
            estado = linha[16:17] if len(linha) > 16 else " "
            if estado == "D":
                continue
            ramos.append({
                "de": int(linha[0:5]),
                "para": int(linha[10:15]),
                "tipo": linha[17:18].strip(),
                "r_pu": _float_campo(linha, 20, 26, 0.0) / 100.0,
                "x_pu": _float_campo(linha, 26, 32, 0.0) / 100.0,
                "b_mvar": _float_campo(linha, 32, 38, 0.0),
                "tap": _float_campo(linha, 38, 43, 1.0),
                "phs_deg": _float_campo(linha, 53, 58, 0.0),
            })

    return sbase, barras, ramos


def montar_ybus(sbase: float, barras: list[dict], ramos: list[dict]) -> tuple[np.ndarray, dict[int, int]]:
    """Constrói a matriz Ybus (em pu na base Sbase) usando o modelo pi nominal."""
    mapa = {b["num"]: idx for idx, b in enumerate(barras)}
    n = len(barras)
    ybus = np.zeros((n, n), dtype=complex)

    # Shunts ligados diretamente às barras (campo Sh de DBAR, em Mvar a 1,0 pu)
    for b in barras:
        i = mapa[b["num"]]
        ybus[i, i] += 1j * (b["shunt_mvar"] / sbase)

    # Linhas de transmissão e transformadores (DLIN)
    for r in ramos:
        i = mapa[r["de"]]
        k = mapa[r["para"]]
        z_km = complex(r["r_pu"], r["x_pu"])
        y_km = 1.0 / z_km
        b_sh = r["b_mvar"] / sbase
        tap = r["tap"] * np.exp(1j * np.radians(r["phs_deg"]))

        ybus[i, i] += (y_km + 1j * b_sh / 2.0) / (abs(tap) ** 2)
        ybus[k, k] += y_km + 1j * b_sh / 2.0
        ybus[i, k] -= y_km / np.conj(tap)
        ybus[k, i] -= y_km / tap

    return ybus, mapa


def gerar_tabela_latex(ybus: np.ndarray, barras: list[dict]) -> str:
    """Formata Ybus em duas matrizes LaTeX (Condutância G e Susceptância B) para formato IEEE."""
    n = len(barras)
    cols = "c|" + "r" * n
    cabecalho = " & ".join(f"\\textbf{{B{b['num']}}}" for b in barras)

    def bloco_matriz(matriz: np.ndarray, legenda: str, label: str) -> str:
        linhas = [
            "\\begin{table*}[t]",
            "\\centering",
            f"\\caption{{{legenda}}}",
            f"\\label{{{label}}}",
            "\\scriptsize",
            f"\\begin{{tabular}}{{{cols}}}",
            "\\hline",
            f"Barra & {cabecalho} \\\\",
            "\\hline",
        ]
        for idx, b in enumerate(barras):
            vals = " & ".join(
                f"{matriz[idx, j]:.3f}".replace(".", ",") if abs(matriz[idx, j]) > 1e-6 else "0"
                for j in range(n)
            )
            linhas.append(f"\\textbf{{B{b['num']}}} & {vals} \\\\")
        linhas += ["\\hline", "\\end{tabular}", "\\end{table*}"]
        return "\n".join(linhas)

    tex_g = bloco_matriz(ybus.real, "Parte real (matriz de condutâncias $\\mathbf{G}$) da $\\mathbf{Y}_{\\text{bus}}$ do STB-9 em pu ($S_{\\text{base}} = 100$~MVA).", "tab:ybus_g")
    tex_b = bloco_matriz(ybus.imag, "Parte imaginária (matriz de susceptâncias $\\mathbf{B}$) da $\\mathbf{Y}_{\\text{bus}}$ do STB-9 em pu ($S_{\\text{base}} = 100$~MVA).", "tab:ybus_b")
    return tex_g + "\n\n" + tex_b + "\n"


def main() -> None:
    arquivo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "STB9_BASE.PWF"
    sbase, barras, ramos = ler_pwf_rede(arquivo)
    ybus, _ = montar_ybus(sbase, barras, ramos)

    print(f"Arquivo lido: {arquivo.name} | Sbase = {sbase:.1f} MVA | Barras = {len(barras)} | Ramos = {len(ramos)}\n")
    print("Admitancias serie e shunts por ramo (em pu):")
    print(f"{'De-Para':<9} | {'z_km (pu)':<20} | {'y_km (pu)':<22} | {'jb_sh/2 (pu)':<12}")
    print("-" * 72)
    for r in ramos:
        z = complex(r["r_pu"], r["x_pu"])
        y = 1.0 / z
        b_half = (r["b_mvar"] / sbase) / 2.0
        print(f"{r['de']:>2}-{r['para']:<6} | {z.real:6.4f}{z.imag:+7.4f}j     | {y.real:7.4f}{y.imag:+8.4f}j     | j{b_half:6.4f}")

    print("\nMatriz Ybus (9x9) em pu (Y = G + jB):")
    for i, b in enumerate(barras):
        celulas = [
            f"{ybus[i, j].real:7.3f}{ybus[i, j].imag:+7.3f}j" if abs(ybus[i, j]) > 1e-6 else f"{'0':^15}"
            for j in range(len(barras))
        ]
        print(f"B{b['num']}: " + " ".join(celulas))

    simetrica = np.allclose(ybus, ybus.T)
    print(f"\nVerificacao de simetria (Ybus == Ybus^T): {'OK' if simetrica else 'NAO'}")

    saida_tex = Path(__file__).with_name("ybus_latex.tex")
    saida_tex.write_text(gerar_tabela_latex(ybus, barras), encoding="utf-8")
    print(f"Tabelas LaTeX salvas em: {saida_tex.name}")


if __name__ == "__main__":
    main()
