# Letra B — Tensões, Fases e Fluxos do Caso Base

**Status:** ✅ **CONCLUÍDO**

> **Enunciado:** *b) Determine as tensões em módulo e fase em todas as barras e os fluxos de carga ativa e reativa em todas as linhas (sentido dos fluxos).*

---

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `RBAR_base.rel` | Relatório oficial de Barras CA gerado no ANAREDE (V11.07.00) com módulos de tensão (pu), ângulos de fase ($^\circ$), gerações e cargas de todas as 9 barras. |
| `RLIN_base.rel` | Relatório completo do sistema gerado no ANAREDE contendo todos os fluxos ativos (MW), reativos (Mvar), sentidos ($k \rightarrow m$), carregamentos (%) e perdas por circuito. |
| `item_b_latex.tex` | Tabelas formatadas em LaTeX (padrão IEEE) com os resultados nodais e os fluxos nos 10 circuitos para inserção direta no artigo. |

---

## ✅ O que já foi feito
- [x] Simulação completa e convergência do Caso Base (`../STB9_BASE.PWF`) via Newton-Raphson no ANAREDE.
- [x] Extração dos relatórios oficiais (`RBAR_base.rel` e `RLIN_base.rel`).
- [x] Geração das tabelas LaTeX (`item_b_latex.tex`) com o sentido real de cada fluxo (destacando a inversão $8 \rightarrow 6$ na LT `6-8` e o efeito capacitivo das LTs em carregamento leve).

## 📌 O que falta
* **Nada.** Item 100% finalizado (basta inserir as tabelas de `item_b_latex.tex` no artigo).
