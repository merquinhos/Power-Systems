# Letra C — Capacidade Máxima, Carregamento, Perdas e Diagrama

**Status:** ✅ **CONCLUÍDO**

> **Enunciado:** *c) Para o resultado do Fluxo de Carga, determinar o estado das linhas de transmissão: Máxima potência que as linhas podem transmitir, o estado de carga atual das linhas (faça uma avaliação se as linhas estão perto do seu limite, de acordo com o que estabelece a norma), calcular também perdas das linhas de transmissão e desenhar o diagrama de Fluxo de P e Q em todas as linhas.*

---

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `Diagrama_melhorado_STB9.pdf` | Diagrama unifilar completo do Caso Base exportado do ANAREDE com tensões e fluxos de $P$ (MW) e $Q$ (Mvar) em todas as linhas. |
| `analisar_letra_c.py` | Script Python que lê `../STB9_BASE.PWF` e `../Letra B/RLIN_base.rel`, calcula a máxima potência transmissível ($P_{\text{máx,est}}$, modelo $\pi$ e limite prático angular), avalia o carregamento frente a $C_n$ e $C_e$, computa as perdas por circuito e gera figura e tabelas LaTeX. |
| `figuras/fig_letra_c_estado_linhas.(pdf/png)` | Figura dupla para o artigo: (a) carregamento atual (%) frente aos limites normal ($C_n$) e emergência ($C_e$); (b) perdas ativas (MW e %) por LT. |
| `tabela_letra_c_latex.tex` | Tabelas prontas em LaTeX (IEEE) com capacidade máxima, carregamento, folga e perdas ativas/reativas de todos os circuitos. |
| `texto_letra_c_latex.tex` | Subseção completa em LaTeX pronta para colar no artigo (com equacionamento, avaliação normativa ONS/PRODIST/Adendo I e chamadas às figuras e tabelas). |
| `saida_letra_c.txt` | Resumo tabular impresso pela execução de `analisar_letra_c.py`. |

---

## ✅ O que já foi feito
- [x] Desenho do diagrama unifilar de fluxo de $P$ e $Q$ (`Diagrama_melhorado_STB9.pdf`).
- [x] Cálculo da máxima potência transmissível teórica ($V_k V_m / X_{km}$ e modelo $\pi$ completo com perdas) e comparação com o limite térmico ($C_n = 200\text{ MVA}$, $C_e = 220\text{ MVA}$).
- [x] Avaliação do estado de carga atual das linhas e atendimento às normas (ONS/PRODIST/Adendo I) — maior LT em $69{,}3\%$ (`3–8`), maior trafo em $77{,}7\%$ (`1–3`), sem sobrecarga térmica no Caso Base, com tensão da Barra 9 ($0{,}952\text{ pu}$) como principal ponto de atenção.
- [x] Cálculo completo das perdas ativas ($5{,}38\text{ MW}$ = $1{,}63\%$ da geração) e reativas ($-92{,}72\text{ Mvar}$ líquidos).
- [x] Figura, tabelas LaTeX e texto pronto para o artigo.

## 📌 O que falta
* **Nada.** Item 100% finalizado (basta subir os PDFs e o conteúdo de `tabela_letra_c_latex.tex` / `texto_letra_c_latex.tex` no Overleaf).

## ▶️ Como reproduzir
```powershell
pip install numpy matplotlib
cd "Letra C"
python analisar_letra_c.py
```
