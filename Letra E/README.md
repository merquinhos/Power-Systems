# Letra E — Estratégia de Melhoria para o Pior Cenário (`150%` Simultâneo)

**Status:** ⏳ **A FAZER**

> **Enunciado:** *e) Para o pior cenário, isto é, quando as cargas estão em 150%, analisar quais barras estão com uma queda de tensão acentuada e qual seria a melhor estratégia para melhorar esse perfil de tensão. (Dica: pode adicionar uma nova linha de transmissão de interligação para as barras com pior perfil de tensão, ou pode adicionar uma fonte de geração distribuída nas barras com pior perfil de tensão, ou adicionar compensadores capacitivos ou outra estratégia para melhorar o perfil de tensões no sistema).*

---

## 📁 Arquivos desta Pasta
*(Ainda não há arquivos simulados nesta pasta — adicionar aqui os `.PWF`, `.rel` e scripts referentes à mitigação.)*

---

## 📌 O que falta fazer
- [ ] Diagnosticar a partir de `../Letra D/cenarios/ALL/ALL_150.rel` as barras mais críticas (`Bar-9`: $0{,}807\text{ pu}$; `Bar-7`: $0{,}837\text{ pu}$; `Bar-8`: $0{,}861\text{ pu}$) e os gargalos (`Trafo 1-3` em $133{,}6\%$ e `LT 3-8` em $126{,}6\%$).
- [ ] Escolher e justificar a estratégia de melhoria (ex.: compensação reativa shunt / bancos de capacitores, geração distribuída próxima às cargas 7–9 para aliviar `Ger1` e `LT 3-8`, ou reforço com nova LT).
- [ ] Montar o arquivo `.PWF` mitigado a partir do cenário `ALL_150`, rodar no ANAREDE (com `QLIM` verificado) e salvar aqui o `.PWF` e o `.rel` de saída.
