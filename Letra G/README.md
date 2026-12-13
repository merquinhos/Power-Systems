# Letra G — Proposta de Instalação de BESS no STB-9

**Status:** ✅ **CONCLUÍDO**

> **Enunciado:** *g) Como você poderia propor a instalação de uma BESS nessa rede?, logo, faça uma análise de impacto da instalação desse BESS no sistema de 9 barras, apontando os impactos (benefícios) da instalação no sistema.*

---

## 📁 Arquivos desta Pasta

| Arquivo / Subpasta | Descrição |
| :--- | :--- |
| `G1_125_BESS_B7.PWF` / `.rel` / `.lst` | **Etapa 1 (Alocação a 125%):** BESS de `50 MW / ±40 Mvar` na Barra 7 (`NEWT + QLIM`). |
| `G2_125_BESS_B8.PWF` / `.rel` / `.lst` | **Etapa 1 (Alocação a 125%):** BESS de `50 MW / ±40 Mvar` na Barra 8 (`NEWT + QLIM`). |
| `G3_125_BESS_B9.PWF` / `.rel` / `.lst` | **Etapa 1 (Alocação a 125%):** BESS de `50 MW / ±40 Mvar` na Barra 9 (`NEWT + QLIM`) — **melhor ponto**. |
| `G4_BASE_BESS_B9_STANDBY.PWF` / `.rel` / `.lst` | **Etapa 2 (Ciclo diário na Barra 9 — 100 MW / ±75 Mvar):** Caso Base `100%` em *standby* (`V9 = 0,990 pu`, `P = 0 MW`, `Q = +24,3 Mvar`). |
| `G5_T25_BESS_B9_CARGA.PWF` / `.rel` / `.lst` | **Etapa 2 (Ciclo diário na Barra 9):** Carga leve `25%` carregando (`P = -40 MW`, `Q = -41,5 Mvar`) — elimina sobretensão Ferranti (`1,069 -> 1,025 pu`). |
| `G6_T150_BESS_B9_DESCARGA.PWF` / `.rel` / `.lst` | **Etapa 2 (Ciclo diário na Barra 9):** Ponta `150%` descarregando (`P = +100 MW`, `Q = +61,9 Mvar`) — `Vmin = 0,970 pu`, `Pg1 = 246,8 MW`, perdas `-69,5%`. |
| `resultados_letra_g.py` | Script Python que lê os relatórios `.rel` do ANAREDE e gera as figuras e tabelas LaTeX. |
| `figuras/` | Figuras vetoriais `.pdf` (Overleaf) e `.png` 300 dpi: `fig_letra_g_alocacao` e `fig_letra_g_ciclo_diario`. |
| `tabela_letra_g_alocacao_latex.tex` | Tabela LaTeX da análise locacional a 125% (Sem BESS × B7 × B8 × B9). |
| `tabela_letra_g_operacao_latex.tex` | Tabela LaTeX do desempenho operacional no ciclo diário (25%, 100%, 150%). |
| `texto_letra_g_latex.tex` | Subseção completa em LaTeX pronta para colar no artigo (`\subsection` + figuras + tabelas + impactos/benefícios). |
| `resumo_letra_g.txt` | Resumo numérico direto dos 6 cenários simulados no ANAREDE. |

---

## ✅ O que já foi feito
- [x] Sensibilidade locacional a `125%` no ANAREDE (`NEWT + QLIM`) nas Barras 7, 8 e 9 (`G1`–`G3`), comprovando a **Barra 9** como ótima (`Vmin = 0,973 pu`, perdas de `5,1 MW`).
- [x] Dimensionamento do BESS definitivo na Barra 9 (**`100 MW / ±75 Mvar / 400 MWh`**) e simulação do ciclo diário em `25%`, `100%` e `150%` (`G4`–`G6`).
- [x] Geração automática de gráficos (`figuras/`), tabelas LaTeX (`tabela_letra_g_*_latex.tex`) e texto completo (`texto_letra_g_latex.tex`).

## 📌 O que falta
* **Nada.** Item 100% finalizado (basta subir os PDFs de `figuras/` e usar os `*_latex.tex` no Overleaf).

## ▶️ Como atualizar gráficos e tabelas
```powershell
pip install numpy matplotlib
cd "Letra G"
python resultados_letra_g.py
```
