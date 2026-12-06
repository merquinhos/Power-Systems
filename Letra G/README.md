# Letra G — Proposta de Instalação de BESS no STB-9

**Status:** ⏳ **A FAZER**

> **Enunciado:** *g) Como você poderia propor a instalação de uma BESS nessa rede?, logo, faça uma análise de impacto da instalação desse BESS no sistema de 9 barras, apontando os impactos (benefícios) da instalação no sistema.*

---

## 📁 Arquivos desta Pasta
*(Adicionar aqui um `.PWF`/`.rel` modelando a BESS em operação de descarga no pico / recarga na madrugada, caso a equipe simule o impacto numericamente no ANAREDE, além das figuras/tabelas de análise.)*

---

## 📌 O que falta fazer
- [ ] Definir localização ótima (ex.: Barra 9 ou Barras 7/8/9), potência (MW / MVA) e capacidade energética (MWh) do BESS com base nos gargalos da Letra D.
- [ ] *(Recomendado)* Simular no ANAREDE dois momentos:
  * **Ponta (`150%`):** BESS injetando potência ativa/reativa (aliviando `Trafo 1-3`, `LT 3-8`, perdas e elevando a tensão na Barra 9).
  * **Carga leve (`25%`):** BESS absorvendo excedente (carregando), ajudando a conter a sobretensão por efeito Ferranti ($1{,}069\text{ pu} \rightarrow \le 1{,}05\text{ pu}$).
- [ ] Redigir a análise completa de impactos e benefícios (suporte de tensão, alívio térmico de transformadores/LTs, redução de perdas, *peak shaving*, controle de reativos via inversor grid-forming/grid-following e postergação de investimentos).
