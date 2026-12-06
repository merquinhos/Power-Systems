# Letra C — Capacidade Máxima, Carregamento, Perdas e Diagrama

**Status:** 🚧 **EM ANDAMENTO**

> **Enunciado:** *c) Para o resultado do Fluxo de Carga, determinar o estado das linhas de transmissão: Máxima potência que as linhas podem transmitir, o estado de carga atual das linhas (faça uma avaliação se as linhas estão perto do seu limite, de acordo com o que estabelece a norma), calcular também perdas das linhas de transmissão e desenhar o diagrama de Fluxo de P e Q em todas as linhas.*

---

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `Diagrama_melhorado_STB9.pdf` | Diagrama unifilar atualizado do Caso Base em PDF vetorial, mostrando tensões, ângulos, gerações, cargas, fluxos de $P$ e $Q$ com sentidos e perdas em todas as linhas. |

*(Os dados numéricos de carregamento percentual e perdas por circuito deste item estão registrados no relatório oficial `../Letra B/RLIN_base.rel`.)*

---

## ✅ O que já foi feito
- [x] Desenho do diagrama completo de fluxo de $P$ e $Q$ (`Diagrama_melhorado_STB9.pdf`).
- [x] Extração dos fluxos aparentes ($S$ em MVA), porcentagens de carregamento frente a $C_n$ ($200\text{ MVA}$ nas LTs; $300$ e $260\text{ MVA}$ nos trafos) e perdas ativas ($5{,}4\text{ MW}$ totais) via `../Letra B/RLIN_base.rel`.

## 📌 O que falta fazer
- [ ] **Cálculo da máxima potência transmissível teórica das linhas:** calcular/apresentar o limite estático teórico ($P_{\max} = \frac{V_1 V_2}{X}$ ou limite térmico nominal $C_n = 200\text{ MVA}$ / emergência $C_e = 220\text{ MVA}$) para cada LT.
- [ ] **Avaliação normativa no texto do artigo:** justificar no texto se as linhas estão próximas do limite operativo considerando a faixa de tensão ($0{,}95$–$1{,}05\text{ pu}$, PRODIST/ONS), capacidade térmica ($C_n$ e $C_e$ do Adendo I — máximo de $69{,}3\%$ na LT `3-8` e $77{,}7\%$ no Trafo `1-3`) e a Barra 9 próxima do limite inferior de tensão ($0{,}952\text{ pu}$).
- [ ] **Tabela consolidada de perdas e carregamentos** em LaTeX para o artigo.
