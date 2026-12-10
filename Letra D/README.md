# Letra D — Variações de Carga nas Barras 7, 8 e 9 (25% a 150%)

**Status:** ✅ **CONCLUÍDO**

> **Enunciado:** *d) Variar as cargas ligadas nas barras 7, 8 e 9 (um de cada vez, e um outro cenário mudando nas três barras de vez) considerando os seguintes patamares de carga: 25%, 50%, 100%, 125% (sobrecarga) e 150% (sobrecarga). Para cada caso analisado deve ser mostrado uma figura mostrando o perfil de tensão em cada uma das 9 barras e as perdas em cada linha de transmissão para depois fazer uma análise do estado das linhas e rede.*

---

## 📁 Arquivos desta Pasta

| Arquivo / Subpasta | Descrição |
| :--- | :--- |
| `conta exata de cada bloco.txt` | Organização dos 4 blocos de variação (B7 isolada, B8 isolada, B9 isolada e B7+B8+B9 simultâneas). |
| `cenarios/B7/`, `cenarios/B8/`, `cenarios/B9/`, `cenarios/ALL/` | Todos os **16 arquivos-fonte `.PWF`** e os **16 relatórios `.rel`** simulados no ANAREDE (`25%`, `50%`, `125%` e `150%`; o patamar `100%` corresponde a `../STB9_BASE.PWF` e `../Letra B/RLIN_base.rel`). |
| `gerar_graficos_letra_d.py` | Script Python que lê automaticamente os 17 relatórios `.rel` do ANAREDE, gera todas as figuras comparativas (perfil de tensão + perdas por linha) e cria `tabela_letra_d_latex.tex`. |
| `figuras/` | Contém as 5 figuras em PDF vetorial (p/ Overleaf) e PNG 300 dpi: `fig_letra_d_B7`, `fig_letra_d_B8`, `fig_letra_d_B9`, `fig_letra_d_ALL` e `fig_letra_d_resumo`. |
| `tabela_letra_d_latex.tex` | Tabela-resumo LaTeX pronta para o artigo com carga total, $V_{\min}$, $V_{\max}$, perdas ativas totais, $P_{g1}$, maior carregamento e violações de todos os 20 pontos de operação. |
| `texto_letra_d_latex.tex` | Subseção completa em LaTeX pronta para colar no artigo com análise de todos os cenários, figuras e tabela. |

---

## ✅ O que já foi feito
- [x] Simulação completa no ANAREDE e salvamento de todos os **16 `.PWF`** + **16 `.rel`** (`cenarios/`).
- [x] Extração automática de dados e geração das 5 figuras em `.pdf` e `.png` (`figuras/`).
- [x] Geração da tabela consolidada (`tabela_letra_d_latex.tex`) e redação completa (`texto_letra_d_latex.tex`) para o artigo.

## 📌 O que falta
* **Nada.** Item 100% finalizado (basta subir os PDFs de `figuras/` e usar `tabela_letra_d_latex.tex` + `texto_letra_d_latex.tex` no Overleaf).

## ▶️ Como atualizar gráficos e tabela
```powershell
pip install numpy matplotlib
cd "Letra D"
python gerar_graficos_letra_d.py
```
