"""Geração de figuras esquemáticas dos dispositivos FACTS e equipamentos em subestação (Letra H)."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle


SAIDA_FIG = Path(__file__).resolve().parent / "figuras"
SAIDA_FIG.mkdir(parents=True, exist_ok=True)


def _caixa(ax, x, y, w, h, texto, cor="#f5f7fa", borda="#2b5c8f", fs=8.0, bold=False, lw=1.2):
    """Desenha caixa arredondada com texto centralizado."""
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.04",
        facecolor=cor, edgecolor=borda, linewidth=lw, zorder=3,
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2, y + h / 2, texto,
        ha="center", va="center", fontsize=fs,
        fontweight="bold" if bold else "normal", color="#111111", zorder=4,
    )


def _trafo_simbolo(ax, cx, cy, r=0.13, vertical=True):
    """Desenha símbolo de transformador de acoplamento (dois círculos)."""
    if vertical:
        c1 = Circle((cx, cy + r * 0.65), r, fill=False, edgecolor="#111111", lw=1.3, zorder=4)
        c2 = Circle((cx, cy - r * 0.65), r, fill=False, edgecolor="#111111", lw=1.3, zorder=4)
    else:
        c1 = Circle((cx - r * 0.65, cy), r, fill=False, edgecolor="#111111", lw=1.3, zorder=4)
        c2 = Circle((cx + r * 0.65, cy), r, fill=False, edgecolor="#111111", lw=1.3, zorder=4)
    ax.add_patch(c1)
    ax.add_patch(c2)


def _terra(ax, x, y):
    """Desenha símbolo de aterramento."""
    ax.plot([x, x], [y, y - 0.12], color="#111111", lw=1.2, zorder=3)
    for k, larg in enumerate([0.22, 0.14, 0.06]):
        yy = y - 0.12 - k * 0.06
        ax.plot([x - larg / 2, x + larg / 2], [yy, yy], color="#111111", lw=1.2, zorder=3)


def gerar_topologias_facts() -> None:
    """Gera figura comparativa com as 4 topologias principais de FACTS."""
    plt.rcParams.update({"font.family": "serif", "font.size": 8.5})
    fig, axs = plt.subplots(2, 2, figsize=(11.5, 7.2), dpi=300)

    for ax in axs.flat:
        ax.set_xlim(0, 6)
        ax.set_ylim(-0.22, 4.2)
        ax.axis("off")

    # ---------------- (a) SVC ----------------
    ax = axs[0, 0]
    ax.set_title("(a) SVC — Compensador Estático de Reativos (Shunt)", fontweight="bold", pad=6)
    ax.plot([0.4, 5.6], [3.55, 3.55], color="#111111", lw=3.0)
    ax.text(0.45, 3.72, "Barramento CA (230 / 500 kV)", fontsize=8, fontweight="bold")
    ax.plot([3.0, 3.0], [3.55, 2.95], color="#111111", lw=1.4)
    _trafo_simbolo(ax, 3.0, 2.73, r=0.14, vertical=True)
    ax.plot([3.0, 3.0], [2.50, 2.15], color="#111111", lw=1.4)
    ax.plot([1.0, 5.0], [2.15, 2.15], color="#111111", lw=1.6)

    for cx, txt, cor in [
        (1.1, "TCR\n(Reator +\nTiristores)", "#fdecea"),
        (3.0, "TSC\n(Capacitor +\nTiristores)", "#e8f4f8"),
        (4.9, "Filtros de\nHarmônicos\n(3ª/5ª/7ª)", "#eef7ea"),
    ]:
        ax.plot([cx, cx], [2.15, 1.85], color="#111111", lw=1.2)
        _caixa(ax, cx - 0.65, 0.75, 1.3, 1.05, txt, cor=cor, borda="#333333", fs=7.6)
        ax.plot([cx, cx], [0.75, 0.45], color="#111111", lw=1.2)
        _terra(ax, cx, 0.45)

    ax.text(3.0, 0.05, "Controla: V da barra e Q (injeção/absorção contínua)", ha="center", fontsize=7.8, style="italic", color="#1a4e8a")

    # ---------------- (b) STATCOM ----------------
    ax = axs[0, 1]
    ax.set_title("(b) STATCOM — Compensador Síncrono Estático (Shunt)", fontweight="bold", pad=6)
    ax.plot([0.4, 5.6], [3.55, 3.55], color="#111111", lw=3.0)
    ax.text(0.45, 3.72, "Barramento CA (230 / 500 kV)", fontsize=8, fontweight="bold")
    ax.plot([3.0, 3.0], [3.55, 2.90], color="#111111", lw=1.4)
    _trafo_simbolo(ax, 3.0, 2.68, r=0.14, vertical=True)
    ax.plot([3.0, 3.0], [2.45, 2.05], color="#111111", lw=1.4)
    _caixa(ax, 1.85, 1.15, 2.3, 0.88, "Conversor VSC / MMC\n(IGBTs em ponte)", cor="#e8f0fe", borda="#1a4e8a", fs=8.0, bold=True)
    ax.plot([3.0, 3.0], [1.15, 0.78], color="#111111", lw=1.4)
    _caixa(ax, 2.15, 0.28, 1.7, 0.48, "Banco Capacitor CC ($V_{dc}$)", cor="#fff4e5", borda="#b26a00", fs=7.5)
    ax.text(4.35, 1.50, "Corrente reativa\nindepende de $V^2$", ha="left", va="center", fontsize=7.5, color="#333333")
    ax.text(3.0, 0.02, "Controla: V da barra e Q com resposta em milissegundos", ha="center", fontsize=7.8, style="italic", color="#1a4e8a")

    # ---------------- (c) TCSC ----------------
    ax = axs[1, 0]
    ax.set_title("(c) TCSC — Capacitor Série Controlado a Tiristor (Série)", fontweight="bold", pad=6)
    ax.plot([0.4, 1.2], [2.42, 2.42], color="#111111", lw=2.2)
    ax.plot([4.8, 5.6], [2.42, 2.42], color="#111111", lw=2.2)
    ax.text(0.45, 2.62, "Linha CA", fontsize=8, fontweight="bold")
    ax.text(5.05, 2.62, "Linha CA", fontsize=8, fontweight="bold")

    # Plataforma isolada tracejada
    plat = FancyBboxPatch((1.2, 0.90), 3.6, 2.82, boxstyle="round,pad=0.05", facecolor="#fafafa", edgecolor="#777777", linestyle="--", lw=1.1, zorder=1)
    ax.add_patch(plat)
    ax.text(3.0, 3.58, "Plataforma Isolada em Alta Tensão (230/500 kV)", ha="center", fontsize=7.6, color="#444444")

    # Tres ramos paralelos: Capacitor, TCR, MOV/Disjuntor bypass
    for yy, txt, cor in [
        (3.08, "Capacitor Série ($C$)", "#e8f4f8"),
        (2.24, "Ramo TCR (Reator + Tiristores)", "#fdecea"),
        (1.38, "Para-raios MOV + Chave Bypass", "#eef7ea"),
    ]:
        ax.plot([1.2, 1.75], [2.42, yy], color="#111111", lw=1.2)
        _caixa(ax, 1.75, yy - 0.28, 2.5, 0.56, txt, cor=cor, borda="#333333", fs=7.6)
        ax.plot([4.25, 4.8], [yy, 2.42], color="#111111", lw=1.2)

    # Isoladores pedestal
    for ix in [1.8, 4.2]:
        ax.plot([ix, ix], [0.90, 0.50], color="#555555", lw=3.0)
        _terra(ax, ix, 0.50)
    ax.text(3.0, -0.08, "Controla: reatância série $X_{LT}$, fluxo $P$ e amortecimento (POD)", ha="center", fontsize=7.8, style="italic", color="#1a4e8a")

    # ---------------- (d) UPFC ----------------
    ax = axs[1, 1]
    ax.set_title("(d) UPFC — Controlador Unificado de Fluxo de Potência (Híbrido)", fontweight="bold", pad=6)
    ax.plot([0.4, 2.9], [3.55, 3.55], color="#111111", lw=2.5)
    ax.plot([4.5, 5.6], [3.55, 3.55], color="#111111", lw=2.5)
    ax.plot([2.9, 3.45], [3.55, 3.55], color="#111111", lw=2.5)
    ax.plot([3.95, 4.5], [3.55, 3.55], color="#111111", lw=2.5)
    ax.text(0.45, 3.75, "Barra Envio", fontsize=8, fontweight="bold")
    ax.text(4.65, 3.75, "Barra Recepção", fontsize=8, fontweight="bold")

    # Trafo shunt
    ax.plot([1.45, 1.45], [3.55, 2.92], color="#111111", lw=1.4)
    _trafo_simbolo(ax, 1.45, 2.70, r=0.13, vertical=True)
    ax.plot([1.45, 1.45], [2.48, 2.10], color="#111111", lw=1.4)
    _caixa(ax, 0.65, 1.25, 1.65, 0.85, "Conversor 1\n(Shunt / STATCOM)", cor="#e8f0fe", borda="#1a4e8a", fs=7.5, bold=True)

    # Trafo serie
    _trafo_simbolo(ax, 3.70, 3.55, r=0.14, vertical=False)
    ax.plot([3.70, 3.70], [3.35, 2.10], color="#111111", lw=1.4)
    _caixa(ax, 2.85, 1.25, 1.75, 0.85, "Conversor 2\n(Série / SSSC)", cor="#fff4e5", borda="#b26a00", fs=7.5, bold=True)

    # Barramento CC comum
    ax.plot([2.30, 2.85], [1.67, 1.67], color="#c62828", lw=2.2)
    ax.plot([2.57, 2.57], [1.67, 0.90], color="#c62828", lw=1.6)
    _caixa(ax, 1.75, 0.35, 1.65, 0.55, "Barramento CC Comum", cor="#fdecea", borda="#c62828", fs=7.5, bold=True)
    ax.text(3.0, 0.02, "Controla simultaneamente: $V$, $P$ e $Q$ na LT", ha="center", fontsize=7.8, style="italic", color="#1a4e8a")

    fig.suptitle("Principais Topologias de Dispositivos FACTS Aplicados a Subestações e Linhas de Transmissão", fontsize=11.5, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.95])

    for ext in ("pdf", "png"):
        fig.savefig(SAIDA_FIG / f"fig_letra_h_topologias_facts.{ext}", bbox_inches="tight")
    plt.close(fig)


def gerar_subestacao_equipamentos() -> None:
    """Gera diagrama dos equipamentos físicos instalados em subestação para sistemas FACTS."""
    plt.rcParams.update({"font.family": "serif", "font.size": 8.5})
    fig, ax = plt.subplots(figsize=(11.5, 6.8), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.8)
    ax.axis("off")

    # Tres zonas fisicas da subestacao com faixas claras de separacao para setas
    zonas = [
        (0.2, 4.95, 11.6, 2.55, "#f4f8fb", "#1a4e8a", "1. PÁTIO DE ALTA TENSÃO (230 kV / 500 kV — AO AR LIVRE)"),
        (0.2, 2.40, 11.6, 2.05, "#fffaf2", "#b26a00", "2. SALA DE VÁLVULAS / ELETROCENTRO (AMBIENTE CLIMATIZADO)"),
        (0.2, 0.15, 11.6, 1.55, "#f4faf4", "#1b5e20", "3. SALA DE CONTROLE, PROTEÇÃO E TELECOMUNICAÇÃO"),
    ]
    for x, y, w, h, fc, ec, tit in zonas:
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.08",
                              facecolor=fc, edgecolor=ec, lw=1.4, linestyle="-", zorder=1)
        ax.add_patch(rect)
        ax.text(x + 0.18, y + h - 0.14, tit, fontsize=8.5, fontweight="bold", color=ec, va="top", zorder=2)

    # Barramento principal no patio AT
    ax.plot([0.6, 11.4], [6.75, 6.75], color="#111111", lw=3.2, zorder=3)
    ax.text(0.65, 6.90, "Barramento Principal da Subestação (CA)", fontsize=8.2, fontweight="bold")

    # Ramos no patio AT
    blocos_patio = [
        (0.55, 5.15, 2.35, 1.20, "Manobra e Proteção AT\n• Chaves Seccionadoras\n• Disjuntor de Bypass/Manobra\n• TCs e TPs de Medição\n• Para-raios ZnO / MOV", "#ffffff", "#1a4e8a"),
        (3.25, 5.15, 2.45, 1.20, "Transformador de\nAcoplamento\n• Elevador / Abaixador\n  (ex.: 230 kV / 15–35 kV)\n• Buchas AT e Resfriamento", "#e8f0fe", "#1a4e8a"),
        (6.05, 5.15, 2.65, 1.20, "Elementos Reativos de Pátio\n• Reatores a Núcleo de Ar (TCR)\n• Bancos de Capacitores (TSC)\n• Filtros Passivos de\n  Harmônicos (3ª, 5ª, 7ª, 11ª)", "#e8f4f8", "#1a4e8a"),
        (9.05, 5.15, 2.45, 1.20, "Bay Série (para TCSC/SSSC)\n• Plataforma Isolada AT\n• Isoladores Pedestal\n• Banco Série + MOV\n• Disjuntor de Bypass Rápido", "#eef7ea", "#1a4e8a"),
    ]
    for x, y, w, h, txt, fc, ec in blocos_patio:
        ax.plot([x + w / 2, x + w / 2], [6.75, y + h], color="#111111", lw=1.3, zorder=2)
        _caixa(ax, x, y, w, h, txt, cor=fc, borda=ec, fs=7.4)

    # Ligacoes Patio -> Sala de Valvulas (na faixa livre entre 4.95 e 4.45)
    for cx in [3.20, 10.27]:
        ax.annotate("", xy=(cx, 4.45), xytext=(cx, 4.95),
                    arrowprops=dict(arrowstyle="<->", color="#333333", lw=1.5), zorder=5)
    ax.text(6.75, 4.70, "Barramentos / Cabos de Potência (Média e Alta Tensão)", ha="center", va="center",
            fontsize=7.5, color="#333333", fontweight="bold", zorder=6)

    # Sala de Valvulas
    blocos_valvulas = [
        (0.55, 2.58, 3.30, 1.38, "Válvulas de Potência (FACTS)\n• SVC / TCSC: Pilhas de Tiristores\n  em série/antiparalelo\n• STATCOM / UPFC: Conversor VSC / MMC\n  (módulos IGBT de alta tensão)", "#fdecea", "#b26a00"),
        (4.25, 2.58, 3.45, 1.38, "Elo CC e Proteção Interna\n• Banco de Capacitores CC (VSC)\n• Reatores de Alisamento / di/dt\n• Circuitos Snubber e Divisores RC\n• Barramentos Blindados (GIS/AIS)", "#fff4e5", "#b26a00"),
        (8.10, 2.58, 3.40, 1.38, "Sistema Auxiliar de Arrefecimento\n• Circuito Fechado de Água Deionizada\n• Trocadores de Calor Água–Ar / Glicol\n• Bombas Redundantes e Monitoramento\n  Térmico dos Semicondutores", "#ffffff", "#b26a00"),
    ]
    for x, y, w, h, txt, fc, ec in blocos_valvulas:
        _caixa(ax, x, y, w, h, txt, cor=fc, borda=ec, fs=7.4)

    # Ligacoes Sala de Valvulas -> Controle (na faixa livre entre 2.40 e 1.70)
    ax.annotate("", xy=(2.2, 1.70), xytext=(2.2, 2.40),
                arrowprops=dict(arrowstyle="<->", color="#1b5e20", lw=1.6, ls="--"), zorder=5)
    ax.text(2.38, 2.05, "Disparo por Fibra Óptica (Isolação Galvânica)", fontsize=7.4, color="#1b5e20",
            fontweight="bold", va="center", bbox=dict(facecolor="white", edgecolor="none", pad=1.2), zorder=6)

    ax.annotate("", xy=(6.4, 1.70), xytext=(6.4, 2.40),
                arrowprops=dict(arrowstyle="<->", color="#1b5e20", lw=1.5), zorder=5)
    ax.text(6.58, 2.05, "Sinais de TCs / TPs / Temperatura", fontsize=7.4, color="#1b5e20",
            va="center", bbox=dict(facecolor="white", edgecolor="none", pad=1.2), zorder=6)

    # Sala de Controle e Protecao
    blocos_ctrl = [
        (0.55, 0.30, 3.55, 0.95, "Controle em Tempo Real (DSP / FPGA)\n• Malhas de Controle de V, Q, P e POD\n• Geração de Pulsos PWM / Ângulo de Disparo α", "#e8f5e9", "#1b5e20"),
        (4.45, 0.30, 3.55, 0.95, "Proteção Digital Dedicada\n• Relés Numéricos (Sobrecorrente, Sobretensão)\n• Supervisão de Falha em Tiristores / IGBTs", "#ffffff", "#1b5e20"),
        (8.35, 0.30, 3.15, 0.95, "Supervisão e Operação (SIN)\n• Integração SCADA / EMS e PMUs\n• Coordenação Remota pelo ONS", "#e8f5e9", "#1b5e20"),
    ]
    for x, y, w, h, txt, fc, ec in blocos_ctrl:
        _caixa(ax, x, y, w, h, txt, cor=fc, borda=ec, fs=7.3)

    fig.suptitle("Arquitetura Física e Equipamentos Instalados em Subestação para Sistemas FACTS", fontsize=11.5, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.95])

    for ext in ("pdf", "png"):
        fig.savefig(SAIDA_FIG / f"fig_letra_h_subestacao_equipamentos.{ext}", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    gerar_topologias_facts()
    gerar_subestacao_equipamentos()
    print("Figuras da Letra H geradas em:", SAIDA_FIG)


if __name__ == "__main__":
    main()
