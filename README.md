# ⚡ Análise de Fluxo de Potência — Sistema Teste Brasileiro de 9 Barras (STB-9)

Repositório da equipe (**UFCG / CEEI / DEE — Sistemas Elétricos 2026.2**) destinado ao versionamento das simulações no **ANAREDE (V11.07.00)**, scripts em **Python**, relatórios, figuras e tabelas LaTeX para a **Atividade I — Fluxo de Carga** no sistema **STB-9** ($S_{\text{base}} = 100\text{ MVA}$).

> **Prazos da Disciplina:**
> * **Entrega do artigo (LaTeX / IEEE 2 colunas) + arquivos-fonte ANAREDE (`.pwf`):** `14/12/2026` até `12h00`
> * **Apresentação:** `15/12/2026` às `08h00`

---

## 📁 Estrutura e Finalidade dos Arquivos

### Raiz do Repositório (Caso Base e Matriz $Y_{\text{bus}}$)
| Arquivo | Tipo | Finalidade no Projeto |
| :--- | :--- | :--- |
| `STB9_BASE.PWF` | Dados de Rede (ANAREDE) | Arquivo-fonte principal do Caso Base com todos os blocos completos (`TITU`, `DBAR`, `DLIN`, `DGER`, `DGLT`, `DARE`, `DGBT`): 9 barras, 2 geradores (Barra 1 Slack $V\theta$ e Barra 2 PV), 5 cargas ($325\text{ MW} / 153\text{ Mvar}$), 8 linhas de $230\text{ kV}$ e 2 transformadores (`1-3` e `2-4` de $13{,}8/230\text{ kV}$). |
| `RBAR_base.rel` | Relatório de Barras | Saída do ANAREDE contendo tensões em módulo (pu), ângulos de fase ($^\circ$), geração e cargas das 9 barras no Caso Base (`100%`). |
| `RLIN_base.rel` | Relatório Completo / Linhas | Saída do ANAREDE com fluxos ativos (MW), reativos (Mvar), carregamento percentual (%) e perdas por circuito + totais da área no Caso Base. |
| `Diagrama_melhorado_STB9.pdf` | Diagrama Unifilar (PDF) | Diagrama unifilar atualizado do Caso Base em formato vetorial, pronto para inserção no artigo em LaTeX (**Item c**). |
| `montar_ybus.py` | Script Python | Lê os dados diretamente do `.PWF`, calcula e valida a matriz admitância de barra $\mathbf{Y}_{\text{bus}}$ ($9 \times 9$) em pu na base $100\text{ MVA}$ e gera tabelas LaTeX (**Item a**). |

### Pasta `Letra D/` (Variações de Carga — 25%, 50%, 100%, 125% e 150%)
| Arquivo / Subpasta | Tipo | Finalidade no Projeto |
| :--- | :--- | :--- |
| `Letra D/conta exata de cada bloco.txt` | Guia de Cenários | Define os 4 blocos simulados: **Bloco 1 (só Barra 7)**, **Bloco 2 (só Barra 8)**, **Bloco 3 (só Barra 9)** e **Bloco 4 (Barras 7, 8 e 9 juntas)**. |
| `Letra D/cenarios/B7/` | Relatórios `.rel` | Saídas do ANAREDE para variação individual na **Barra 7** (`B7_25.rel`, `B7_50.rel`, `B7_125.rel`, `B7_150.rel`; o `100%` é o `RLIN_base.rel`). |
| `Letra D/cenarios/B8/` | Relatórios `.rel` | Saídas do ANAREDE para variação individual na **Barra 8** (`B8_25.rel`, `B8_50.rel`, `B8_125.rel`, `B8_150.rel`). |
| `Letra D/cenarios/B9/` | Relatórios `.rel` | Saídas do ANAREDE para variação individual na **Barra 9** (`B9_25.rel`, `B9_50.rel`, `B9_125.rel`, `B9_150.rel`). |
| `Letra D/cenarios/ALL/` | Relatórios `.rel` | Saídas do ANAREDE para variação simultânea nas **Barras 7, 8 e 9** (`ALL_25.rel`, `ALL_50.rel`, `ALL_125.rel`, `ALL_150.rel`). |
| `Letra D/gerar_graficos_letra_d.py` | Script Python | Lê automaticamente os 17 relatórios `.rel` (4 blocos $\times$ 5 patamares), gera as figuras de perfil de tensão e perdas nas LTs e monta a tabela LaTeX. |
| `Letra D/tabela_letra_d.tex` | Tabela LaTeX | Tabela-resumo pronta para o Overleaf com $V_{\min}$, $V_{\max}$, perdas totais, geração $P_{g1}$, maior carregamento (%) e violações de todos os cenários. |
| `Letra D/figuras/` | Figuras (`.pdf` e `.png`) | 5 figuras prontas em alta resolução: `fig_letra_d_B7`, `fig_letra_d_B8`, `fig_letra_d_B9`, `fig_letra_d_ALL` e `fig_letra_d_resumo`. |

---

## ✅ Status e Progresso da Equipe

### Já Temos / Concluído
- [x] **Modelagem Base no ANAREDE (`STB9_BASE.PWF`):** rede completa com limites de tensão (`DGLT`: $0{,}95$–$1{,}05\text{ pu}$), tensões base (`DGBT`: $13{,}8\text{ kV}$ / $230\text{ kV}$), área (`DARE`) e limites de geradores (`DGER`: $250\text{ MW}$ e $200\text{ MW}$).
- [x] **Item (a) — Matriz Admitância ($\mathbf{Y}_{\text{bus}}$):** cálculo e validação implementados em `montar_ybus.py` a partir do arquivo `.PWF`.
- [x] **Item (b) — Tensões e Fluxos no Caso Base:** resultados extraídos via ANAREDE em `RBAR_base.rel` e `RLIN_base.rel`.
- [x] **Item (c) — Diagrama de Fluxos e Dados de Perdas/Carregamento:** diagrama vetorial atualizado (`Diagrama_melhorado_STB9.pdf`) e carregamentos/perdas medidos em `RLIN_base.rel` *(falta apenas redigir o cálculo da máxima potência transmissível teórica e análise normativa no artigo)*.
- [x] **Item (d) — Simulações e Gráficos de Variação de Carga:** todos os 16 cenários novos + Caso Base simulados no ANAREDE (`Letra D/cenarios/`), gráficos gerados (`Letra D/figuras/`) e tabela LaTeX pronta (`Letra D/tabela_letra_d.tex`).

### 🚧 O Que Ainda Falta Fazer
- [ ] **Item (c) — Fechamento Textual:** calcular a potência máxima transmissível teórica das linhas e consolidar a avaliação normativa de carregamento no artigo.
- [ ] **Item (d) — Análise Escrita + `.PWF` dos Cenários:** redigir no artigo a análise do estado das linhas e rede com base nas figuras geradas *(e, se necessário para a entrega, salvar os arquivos `.PWF` individuais dos cenários da Letra d além dos `.rel`)*.
- [ ] **Item (e) — Estratégia de Mitigação para o Pior Cenário (`ALL_150`):** simular no ANAREDE uma solução (ex.: banco de capacitores shunt, geração distribuída ou nova LT) para corrigir as subtensões e sobrecargas em $150\%$ simultâneo.
- [ ] **Item (f) — Antes e Depois + Estabilidade de Tensão:** plotar o perfil comparativo de tensões (antes vs. depois da mitigação) e redigir a análise de estabilidade de tensão.
- [ ] **Item (g) — Proposta de Instalação de BESS:** propor a alocação de um sistema BESS no STB-9 e analisar seus impactos e benefícios operativos na rede.
- [ ] **Item (h) — Pesquisa sobre Dispositivos FACTS:** elaborar pesquisa detalhada sobre aplicação prática de FACTS no controle e operação de LTs e subestações, incluindo os equipamentos instalados em subestação.
- [ ] **Artigo Final em LaTeX (Overleaf — IEEE 2 colunas):** integrar Resumo, Introdução, Fundamentação Teórica (Gauss-Seidel e Newton-Raphson), Metodologia/Equacionamento, Resultados e Discussões, Conclusões, Referências e Anexos (códigos Python e `.PWF`), além de montar a apresentação.

---

## 📊 Principais Resultados Obtidos Até Aqui

### 1. Caso Base (`100%`)
* **Geração Total:** $330{,}4\text{ MW}$ e $60{,}3\text{ Mvar}$ (Gerador 1: $230{,}4\text{ MW}$; Gerador 2: $100{,}0\text{ MW}$)
* **Demanda Total:** $325{,}0\text{ MW}$ e $153{,}0\text{ Mvar}$ | **Perdas Ativas:** $5{,}4\text{ MW}$ ($-92{,}7\text{ Mvar}$ líquidos pelo efeito capacitivo das LTs)
* **Menor Tensão:** $0{,}952\text{ pu} \angle -18{,}2^\circ$ na **Barra 9 (Bar-9 Car5)** — ainda dentro da faixa ($0{,}950$–$1{,}050\text{ pu}$), mas no limite inferior
* **Maior Carregamento:** Trafo `1-3` ($77{,}7\%$ de $300\text{ MVA}$) e LT `3-8` ($69{,}3\%$ de $200\text{ MVA}$)

### 2. Resumo da Letra (d) — Destaques para o Artigo
* **Carga leve simultânea (`ALL_25`):** ocorre **sobretensão** nas barras 7 ($1{,}056\text{ pu}$), 8 ($1{,}055\text{ pu}$) e 9 (**$1{,}069\text{ pu}$**) devido ao **efeito Ferranti** (excesso de reativo capacitivo das LTs de $230\text{ kV}$).
* **Sobrecargas individuais (`B7`, `B8`, `B9` em `125%` e `150%`):** nenhuma linha excede $100\%$ de $C_n$ (máximo de $95{,}7\%$ no Trafo `1-3` em `B8_150`), porém já há **subtensão** ($V_9$ cai para $0{,}901\text{ pu}$ em `B9_150`) e o Gerador 1 supera $P_{\max} = 250\text{ MW}$.
* **Pior Cenário (`ALL_150` — 3 barras em `150%`):**
  * **Todas** as barras PQ (`3` a `9`) violam o limite inferior de $0{,}95\text{ pu}$, chegando a **$0{,}807\text{ pu}$** na Barra 9 e **$0{,}837\text{ pu}$** na Barra 7;
  * Perdas totais sobem para **$17{,}4\text{ MW}$** (+222%), concentradas na LT `3-8` ($6{,}39\text{ MW}$) e LT `3-5` ($3{,}95\text{ MW}$);
  * **Sobrecargas térmicas (`SUP`):** Trafo `1-3` (**$133{,}6\%$**) e LT `3-8` (**$126{,}6\%$**);
  * **Limites das usinas:** `Ger1` atinge $358{,}9\text{ MW} / 178{,}7\text{ Mvar}$ e `Ger2` atinge $117{,}8\text{ Mvar}$ (superando $P_{\max}$ e $Q_{\max}$ — cenários rodados sem bloqueio `QLIM`).

---

## 🚀 Como Reproduzir as Simulações e Gráficos

1. **No ANAREDE:**
   * Carregue a rede em `Caso > Carregar... > STB9_BASE.PWF` e execute `FP` (`NEWT`, `QLIM`).
   * *Atenção:* ao simular os cenários dos itens `(e)` e `(g)`, salve em novos arquivos (ex.: `STB9_150_Mitigado.PWF`) para não sobrescrever `STB9_BASE.PWF`.
2. **No Python (Matriz $\mathbf{Y}_{\text{bus}}$):**
   ```powershell
   pip install numpy
   python montar_ybus.py
   ```
3. **No Python (Gráficos e Tabela da Letra d):**
   ```powershell
   pip install numpy matplotlib
   python "Letra D\gerar_graficos_letra_d.py"
   ```
