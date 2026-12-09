# ⚡ Análise de Fluxo de Potência — Sistema Teste Brasileiro de 9 Barras (STB-9)

Repositório da equipe (**UFCG / CEEI / DEE — Sistemas Elétricos 2026.2**) com as simulações no **ANAREDE (V11.07.00)**, scripts em **Python**, relatórios, figuras e tabelas LaTeX para a **Atividade I — Fluxo de Carga** no sistema **STB-9** ($S_{\text{base}} = 100\text{ MVA}$).

> **Prazos da Disciplina:**
> * **Entrega do artigo (LaTeX / IEEE 2 colunas) + arquivos-fonte ANAREDE (`.pwf`):** `14/12/2026` até `12h00`
> * **Apresentação:** `15/12/2026` às `08h00`

---

## 🗺️ Mapa Geral das Pastas e Status

| Pasta / Arquivo | Item | Status | Resumo do Conteúdo e Pendências |
| :--- | :---: | :---: | :--- |
| `STB9_BASE.PWF` | Base | ✅ **Pronto** | Arquivo-fonte mestre do Caso Base no ANAREDE (`TITU`, `DBAR`, `DLIN`, `DGER`, `DGLT`, `DARE`, `DGBT`). |
| [`Letra A/`](./Letra%20A/) | **(a)** | ✅ **Concluído** | Matriz $\mathbf{Y}_{\text{bus}}$ $9\times 9$ em `montar_ybus.py` + `ybus_latex.tex`. Só falta colar no artigo/Anexo. |
| [`Letra B/`](./Letra%20B/) | **(b)** | ✅ **Concluído** | Relatórios oficiais `RBAR_base.rel`, `RLIN_base.rel` e tabelas `item_b_latex.tex`. |
| [`Letra C/`](./Letra%20C/) | **(c)** | 🚧 **Em Andamento** | Já tem `Diagrama_melhorado_STB9.pdf` e dados de perdas/carregamento. Falta cálculo de $P_{\max}$ teórico e avaliação normativa no texto. |
| [`Letra D/`](./Letra%20D/) | **(d)** | 🚧 **Em Andamento** | Já tem os 16 `.rel` em `cenarios/`, `gerar_graficos_letra_d.py`, 5 figuras em `figuras/` e `tabela_letra_d.tex`. Falta redação e (opcional/recomendado) `.pwf` individuais. |
| [`Letra E/`](./Letra%20E/) | **(e)** | ⏳ ✅ **Concluído**  | Escolher e simular no ANAREDE a mitigação para o pior cenário (`ALL_150`). |
| [`Letra F/`](./Letra%20F/) | **(f)** | ⏳ ✅ **Concluído**  | Plotar perfil **Antes × Depois** da Letra E e realizar análise de estabilidade de tensão. |
| [`Letra G/`](./Letra%20G/) | **(g)** | ⏳ **A Fazer** | Propor instalação de **BESS** no STB-9 e analisar impactos/benefícios na rede. |
| [`Letra H/`](./Letra%20H/) | **(h)** | ⏳ **A Fazer** | Pesquisa detalhada sobre **dispositivos FACTS** e equipamentos instalados em subestação. |
| *Artigo LaTeX (Overleaf)* | Final | ⏳ **A Fazer** | Redação completa no formato IEEE 2 colunas (incluindo Gauss-Seidel, Newton-Raphson, referências e Anexos). |

*(Cada pasta `Letra A` até `Letra H` possui seu próprio `README.md` detalhando cada arquivo, o que já está pronto e o que falta fazer.)*

---

## 📊 Resumo dos Principais Resultados Obtidos

### Caso Base (`100%`)
* **Geração Total:** $330{,}4\text{ MW}$ / $60{,}3\text{ Mvar}$ (`Ger1`: $230{,}4\text{ MW}$; `Ger2`: $100{,}0\text{ MW}$)
* **Demanda Total:** $325{,}0\text{ MW}$ / $153{,}0\text{ Mvar}$ | **Perdas Ativas:** $5{,}4\text{ MW}$ ($-92{,}7\text{ Mvar}$ líquidos)
* **Menor Tensão:** $0{,}952\text{ pu} \angle -18{,}2^\circ$ na **Barra 9** (dentro da faixa $0{,}950$–$1{,}050\text{ pu}$, no limite)
* **Maior Carregamento:** Trafo `1-3` ($77{,}7\%$ de $300\text{ MVA}$) e LT `3-8` ($69{,}3\%$ de $200\text{ MVA}$)

### Variações de Carga (Letra D)
* **Carga leve (`ALL_25`):** sobretensão de até **$1{,}069\text{ pu}$** na Barra 9 pelo efeito Ferranti.
* **Pior cenário (`ALL_150`):** todas as barras PQ violam $0{,}95\text{ pu}$ ($V_9 = \mathbf{0{,}807\text{ pu}}$), perdas saltam para **$17{,}4\text{ MW}$**, ocorrem sobrecargas `SUP` no Trafo `1-3` (**$133{,}6\%$**) e LT `3-8` (**$126{,}6\%$**), e ambos os geradores excedem limites nominais (`Ger1`: $358{,}9\text{ MW} / 178{,}7\text{ Mvar}$).

---

## 🚀 Como Reproduzir os Scripts e Simulações

1. **No ANAREDE:** abra `STB9_BASE.PWF` (`Caso > Carregar...`) e execute `FP` (`NEWT`, `QLIM`). Ao criar cenários novos (Letras E e G), salve sempre com outro nome dentro da respectiva pasta.
2. **Letra A — Matriz $\mathbf{Y}_{\text{bus}}$:**
   ```powershell
   pip install numpy
   cd "Letra A"
   python montar_ybus.py
   ```
3. **Letra D — Gráficos e Tabela LaTeX:**
   ```powershell
   pip install numpy matplotlib
   cd "Letra D"
   python gerar_graficos_letra_d.py
   ```
