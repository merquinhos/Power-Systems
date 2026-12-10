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
| [`Letra C/`](./Letra%20C/) | **(c)** | ✅ **Concluído** | `Diagrama_melhorado_STB9.pdf`, `analisar_letra_c.py`, figura `fig_letra_c_estado_linhas`, `tabela_letra_c.tex` e `texto_letra_c.tex` prontos. |
| [`Letra D/`](./Letra%20D/) | **(d)** | 🚧 **Em Andamento** | Já tem os 16 `.rel` em `cenarios/`, `gerar_graficos_letra_d.py`, 5 figuras em `figuras/` e `tabela_letra_d.tex`. Falta redação no artigo e (recomendado) gerar os `.pwf` individuais. |
| [`Letra E/`](./Letra%20E/) | **(e)** | ✅ **Concluído** | Simulações `E1`..`E4` e `STB9_ALL150_MITIGADO.PWF` (GD 100 MW B9 + bancos 30/20/30 Mvar) rodadas no ANAREDE + scripts, figuras, tabela e `texto_letras_e_f.tex`. |
| [`Letra F/`](./Letra%20F/) | **(f)** | ✅ **Concluído** | Comparativo Antes × Depois (`F1`..`F4` rodados no ANAREDE de 25% a 125%), curvas $P$--$V$ e $Q$--$V$ e `tabela_letra_f.tex`. |
| [`Letra G/`](./Letra%20G/) | **(g)** | ⏳ **A Fazer** | Propor instalação de **BESS** no STB-9 e analisar impactos/benefícios na rede. |
| [`Letra H/`](./Letra%20H/) | **(h)** | ⏳ **A Fazer** | Pesquisa detalhada sobre **dispositivos FACTS** e equipamentos instalados em subestação. |
| *Artigo LaTeX (Overleaf)* | Final | ⏳ **A Fazer** | Unificar os textos e tabelas já gerados (Introdução, Teoria Gauss-Seidel/Newton-Raphson, Letras A–H, Conclusões, Referências e Anexos). |

*(Cada pasta `Letra A` até `Letra H` possui seu próprio `README.md` detalhando cada arquivo, o que já está pronto e o que falta fazer.)*

---

## 📊 Resumo dos Principais Resultados Obtidos

### Caso Base (`100%`) — Letras (b) e (c)
* **Geração Total:** $330{,}4\text{ MW}$ / $60{,}3\text{ Mvar}$ (`Ger1`: $230{,}4\text{ MW}$; `Ger2`: $100{,}0\text{ MW}$)
* **Demanda Total:** $325{,}0\text{ MW}$ / $153{,}0\text{ Mvar}$ | **Perdas Ativas:** $5{,}38\text{ MW}$ ($1{,}63\%$ da geração) e $-92{,}72\text{ Mvar}$ líquidos
* **Menor Tensão:** $0{,}952\text{ pu} \angle -18{,}2^\circ$ na **Barra 9** (dentro da faixa $0{,}950$–$1{,}050\text{ pu}$, no limite)
* **Maior Carregamento:** Trafo `1-3` ($77{,}7\%$ de $300\text{ MVA}$) e LT `3-8` ($69{,}3\%$ de $200\text{ MVA}$) — limite governante nas LTs é térmico ($C_n = 200\text{ MVA}$), pois $P_{\text{máx,est}} \ge 544\text{ MW}$ em todas as linhas.

### Variações de Carga e Mitigação — Letras (d), (e) e (f)
* **Carga leve (`ALL_25`):** sobretensão de até **$1{,}069\text{ pu}$** na Barra 9 pelo efeito Ferranti.
* **Pior cenário (`ALL_150`):** com `QLIM` o caso **não converge** ($\lambda_{\max} = 1{,}456$); sem `QLIM`, $V_9 = \mathbf{0{,}807\text{ pu}}$, perdas = **$17{,}4\text{ MW}$**, Trafo `1-3` em **$133{,}6\%$** e LT `3-8` em **$126{,}6\%$**.
* **Após mitigação (GD 100 MW na B9 + bancos 30/20/30 Mvar):** tensões entre `0,980` e `0,997 pu`, Trafo `1-3` em `82,5%`, LT `3-8` em `76,0%`, perdas reduzidas para `5,0 MW` e margem de estabilidade de tensão $\lambda_{\max}$ elevada de `1,456` para **`1,964`** (+30,9% de margem sobre 150%).

---

## 🚀 Como Reproduzir os Scripts

```powershell
pip install numpy matplotlib

# Letra A (Ybus)
cd "Letra A"; python montar_ybus.py; cd ..

# Letra C (Capacidade, carregamento e perdas)
cd "Letra C"; python analisar_letra_c.py; cd ..

# Letra D (Variações de carga)
cd "Letra D"; python gerar_graficos_letra_d.py; cd ..

# Letras E e F (Mitigação e estabilidade de tensão)
cd "Letra E"; python letra_e.py; cd ..
cd "Letra F"; python letra_f.py; cd ..
```
