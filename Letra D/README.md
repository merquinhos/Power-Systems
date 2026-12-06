# Letra D — Variações de Carga nas Barras 7, 8 e 9 (25% a 150%)

**Status:** 🚧 **EM ANDAMENTO** *(simulações e gráficos prontos; falta apenas redação e eventual exportação dos `.pwf` individuais)*

> **Enunciado:** *d) Variar as cargas ligadas nas barras 7, 8 e 9 (um de cada vez, e um outro cenário mudando nas três barras de vez) considerando os seguintes patamares de carga: 25%, 50%, 100%, 125% (sobrecarga) e 150% (sobrecarga). Para cada caso analisado deve ser mostrado uma figura mostrando o perfil de tensão em cada uma das 9 barras e as perdas em cada linha de transmissão para depois fazer uma análise do estado das linhas e rede.*

---

## 📁 Arquivos desta Pasta

| Arquivo / Subpasta | Descrição |
| :--- | :--- |
| `conta exata de cada bloco.txt` | Organização dos 4 blocos de variação (B7 isolada, B8 isolada, B9 isolada e B7+B8+B9 simultâneas). |
| `cenarios/B7/`, `cenarios/B8/`, `cenarios/B9/`, `cenarios/ALL/` | Todos os 16 relatórios `.rel` simulados e exportados diretamente do ANAREDE (`25%`, `50%`, `125%` e `150%`; o patamar `100%` corresponde a `../Letra B/RLIN_base.rel`). |
| `gerar_graficos_letra_d.py` | Script Python que lê automaticamente os 17 relatórios `.rel` do ANAREDE, gera todas as figuras comparativas (perfil de tensão + perdas por linha) e cria `tabela_letra_d.tex`. |
| `figuras/` | Contém as 5 figuras em PDF vetorial (p/ Overleaf) e PNG 300 dpi: `fig_letra_d_B7`, `fig_letra_d_B8`, `fig_letra_d_B9`, `fig_letra_d_ALL` e `fig_letra_d_resumo`. |
| `tabela_letra_d.tex` | Tabela-resumo LaTeX com carga total, $V_{\min}$, $V_{\max}$, perdas ativas totais, $P_{g1}$, maior carregamento e violações de todos os 20 pontos de operação. |

---

## ✅ O que já foi feito
- [x] Simulação completa no ANAREDE dos 16 novos cenários + Caso Base (`100%`).
- [x] Extração automática de dados e geração das 5 figuras em `.pdf` e `.png` (`figuras/`).
- [x] Geração da tabela consolidada em LaTeX (`tabela_letra_d.tex`).

## 📌 O que falta fazer
- [ ] **Redigir a análise no artigo:** discutir os achados principais a partir das figuras geradas:
  * **Sobretensão em carga leve (`ALL_25`):** Barra 9 chega a $1{,}069\text{ pu}$ (efeito Ferranti).
  * **Subtensão nas sobrecargas individuais (`125%` e `150%`):** sem sobrecarga térmica nas linhas ($\le 95{,}7\%$), mas Barra 9 cai até $0{,}901\text{ pu}$ (`B9_150`) e `Ger1` ultrapassa $250\text{ MW}$.
  * **Colapso em `ALL_150`:** todas as barras PQ violam $0{,}95\text{ pu}$ ($V_9 = 0{,}807\text{ pu}$), perdas sobem para $17{,}4\text{ MW}$, ocorrem sobrecargas `SUP` no Trafo `1-3` ($133{,}6\%$) e LT `3-8` ($126{,}6\%$) e violação dos limites ativos/reativos dos geradores.
- [ ] **Arquivos `.pwf` dos cenários (recomendado):** gerar/salvar uma cópia `.pwf` de cada um dos 16 cenários caso precisem constar junto aos arquivos-fonte entregues ao professor.

## ▶️ Como atualizar gráficos e tabelas
```powershell
python gerar_graficos_letra_d.py
```
