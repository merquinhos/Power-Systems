# ⚡ Análise de Fluxo de Potência — Sistema Teste Brasileiro de 9 Barras (STB-9)

Repositório destinado à organização, versionamento dos arquivos de simulação no **ANAREDE**, scripts de apoio em **Python** e relatórios da equipe para o estudo de fluxo de carga em regime permanente do sistema **STB-9** (base de 100 MVA).

---

## 📁 Estrutura e Finalidade dos Arquivos

| Arquivo | Tipo | Finalidade no Projeto |
| :--- | :--- | :--- |
| `STB9_BASE.PWF` | Dados de Rede (ANAREDE) | Arquivo fonte principal com os dados elétricos do caso base: 9 barras, 2 geradores (Barra 1 Swing e Barra 2 PV), 5 cargas, 8 linhas de transmissão e 2 transformadores (`1-3` e `2-4`). |
| `STB9_base.lst` | Diagrama Unifilar (ANAREDE) | Desenho gráfico da topologia do sistema para visualização e exportação dos fluxos de potência ativa ($P$) e reativa ($Q$). |
| `RBAR_base.rel` | Relatório de Barras | Saída textual do ANAREDE contendo tensões em módulo (pu), ângulos de fase (°), geração e cargas das 9 barras no caso base. |
| `RLIN_base.rel` | Relatório de Linhas | Saída textual do ANAREDE com fluxos ativos (MW), reativos (Mvar), carregamento percentual (%) e perdas de todos os circuitos e transformadores. |
| `Diagrama_Fluxos_STB9.pdf` | Figura Vetorial | Diagrama unifilar convergido do caso base exportado em PDF para inserção direta no artigo científico (LaTeX). |
| `montar_ybus.py` | Script Python | Calcula e valida a matriz admitância de barra $Y_{bus}$ ($9 \times 9$) em pu a partir dos parâmetros de linha e transformadores, exportando a tabela em formato LaTeX. |

---

## ✅ Status e Progresso da Equipe

### Concluído (Caso Base)
- [x] **Modelagem da Rede:** Criação do arquivo `.PWF` e montagem do diagrama unifilar `.lst` no ANAREDE V11 na base de $100\text{ MVA}$.
- [x] **Convergência do Fluxo de Potência:** Solução via método de Newton-Raphson (`NEWT`) convergida em 3 iterações sem violação de limites operativos.
- [x] **Item (a) — Matriz Admitância ($Y_{bus}$):** Implementação e validação da matriz $9 \times 9$ em pu via script `montar_ybus.py`.
- [x] **Item (b) — Tensões e Fluxos do Caso Base:** Extração completa de módulos, ângulos e fluxos via relatórios `RBAR_base.rel` e `RLIN_base.rel`.
- [x] **Item (c) — Capacidade Máxima, Carregamento e Perdas:** Avaliação dos limites nominais ($200\text{ MVA}$ nas LTs; $300\text{ MVA}$ e $260\text{ MVA}$ nos trafos), balanço de perdas ($5,4\text{ MW}$ ativos) e exportação do diagrama de fluxos (`Diagrama_Fluxos_STB9.pdf`).

### 🚧 Em Andamento / A Fazer
- [ ] **Item (d) — Simulações de Variação de Carga:** Simular os patamares de **$25\%$, $50\%$, $100\%$, $125\%$ e $150\%$** da carga base nas **barras 7, 8 e 9** (individualmente e simultaneamente) e analisar o perfil de tensão, limites operativos e perdas.
- [ ] **Redação Final do Artigo (LaTeX):** Consolidar tabelas, gráficos comparativos, diagramas, discussão dos resultados e anexar os códigos e arquivos fonte na entrega final.

---

## 📊 Resumo dos Resultados do Caso Base (Referência)

* **Geração Total:** $330,4\text{ MW}$ e $60,3\text{ Mvar}$ (Gerador 1: $230,4\text{ MW}$; Gerador 2: $100,0\text{ MW}$)
* **Demanda Total:** $325,0\text{ MW}$ e $153,0\text{ Mvar}$
* **Perdas Totais:** $5,4\text{ MW}$ (ativas) e $-92,7\text{ Mvar}$ (balanço reativo líquido com efeito capacitivo shunt das linhas)
* **Menor Tensão Registrada:** $0,952\text{ pu} \angle -18,2^\circ$ na **Barra 9 (Bar-9 Car5)** — dentro da faixa normativa ($0,950$ a $1,050\text{ pu}$)
* **Elementos Mais Carregados:** Transformador `1-3` ($77,7\%$ de $300\text{ MVA}$) e Linha de Transmissão `3-8` ($69,3\%$ de $200\text{ MVA}$)

---

## 🚀 Como Reproduzir as Simulações

1. **No ANAREDE:**
   * Abra o software e carregue o caso elétrico em `Caso > Ler... > STB9_BASE.PWF`.
   * Carregue o unifilar em `Diagrama > Carregar... > STB9_base.lst`.
   * Execute o fluxo de potência pressionando `FP` (ou `F9`).
   * *Importante:* Ao testar os cenários do **Item (d)**, salve cópias separadas (ex.: `STB9_B7_150.PWF`) para não sobrescrever o `STB9_BASE.PWF`.
2. **No Python (Matriz $Y_{bus}$):**
   * Certifique-se de ter o `numpy` instalado (`pip install numpy`) e execute:
     ```bash
     python montar_ybus.py
     ```
