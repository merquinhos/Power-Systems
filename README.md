# ⚡ Análise de Fluxo de Potência — Sistema Teste Brasileiro de 9 Barras (STB-9)

Repositório da equipe (**UFCG / CEEI / DEE — Sistemas Elétricos 2026.2**) com as simulações no **ANAREDE (V11.07.00)**, scripts em **Python**, relatórios, figuras e arquivos **LaTeX (`*_latex.tex`)** para a **Atividade I — Fluxo de Carga** no sistema **STB-9** ($S_{\text{base}} = 100\text{ MVA}$).

> **Prazos da Disciplina:**
> * **Entrega do artigo (LaTeX / IEEE 2 colunas) + arquivos-fonte ANAREDE (`.pwf`):** `14/12/2026` até `12h00`
> * **Apresentação:** `15/12/2026` às `08h00`
>
> **Regra de nomenclatura:** todo arquivo que vai direto para o relatório no Overleaf possui **`_latex`** no nome (`*_latex.tex`).

---

## 🗺️ Mapa Geral das Pastas e Status

| Pasta / Arquivo | Item | Status | Resumo do Conteúdo e Pendências |
| :--- | :---: | :---: | :--- |
| `STB9_BASE.PWF` / `STB9_base.lst` | Base | ✅ **Pronto** | Arquivo-fonte mestre do Caso Base no ANAREDE (`TITU`, `DBAR`, `DLIN`, `DGER`, `DGLT`, `DARE`, `DGBT`) e diagrama unifilar. |
| [`Letra A/`](./Letra%20A/) | **(a)** | ✅ **Concluído** | Matriz $\mathbf{Y}_{\text{bus}}$ $9\times 9$ em `montar_ybus.py` + `ybus_latex.tex`. |
| [`Letra B/`](./Letra%20B/) | **(b)** | ✅ **Concluído** | Relatórios `RBAR_base.rel`, `RLIN_base.rel` e tabelas `item_b_latex.tex`. |
| [`Letra C/`](./Letra%20C/) | **(c)** | ✅ **Concluído** | `Diagrama_melhorado_STB9.pdf`, `analisar_letra_c.py`, figura `fig_letra_c_estado_linhas`, `tabela_letra_c_latex.tex` e `texto_letra_c_latex.tex`. |
| [`Letra D/`](./Letra%20D/) | **(d)** | ✅ **Concluído** | Todos os **16 `.PWF` + 16 `.rel`** em `cenarios/`, `gerar_graficos_letra_d.py`, 5 figuras em `figuras/`, `tabela_letra_d_latex.tex` e `texto_letra_d_latex.tex`. |
| [`Letra E/`](./Letra%20E/) | **(e)** | ✅ **Concluído** | Simulações `E1`..`E4` e `STB9_ALL150_MITIGADO.PWF` (GD 100 MW B9 + bancos 30/20/30 Mvar) no ANAREDE + `tabela_alternativas_letra_e_latex.tex` e `texto_letras_e_f_latex.tex`. |
| [`Letra F/`](./Letra%20F/) | **(f)** | ✅ **Concluído** | Comparativo Antes × Depois (`F1`..`F4` no ANAREDE de 25% a 125%), curvas $P$--$V$, `tabela_letra_f_latex.tex` e `tabela_letra_f_patamares_latex.tex`. |
| [`Letra G/`](./Letra%20G/) | **(g)** | ⏳ **A Fazer** | Propor instalação de **BESS** no STB-9 e analisar impactos/benefícios na rede. |
| [`Letra H/`](./Letra%20H/) | **(h)** | ✅ **Concluído** | Pesquisa sobre **FACTS** e equipamentos de subestação (`texto_letra_h_latex.tex`, `tabela_letra_h_latex.tex`, `referencias_letra_h_latex.bib` e 2 figuras esquemáticas). |
| *Artigo LaTeX (Overleaf)* | Final | ⏳ **A Fazer** | Juntar os `*_latex.tex` já prontos com Introdução, Teoria (Gauss-Seidel/Newton-Raphson), Letra G, Conclusões, Referências e Anexos. |

*(Cada pasta `Letra A` até `Letra H` possui seu próprio `README.md` detalhando cada arquivo, o que já está pronto e o que falta fazer.)*

---

## 📄 Guia Rápido dos Arquivos LaTeX (`*_latex.tex`) para o Overleaf

| Pasta | Arquivos prontos para o artigo |
| :--- | :--- |
| `Letra A` | `ybus_latex.tex` |
| `Letra B` | `item_b_latex.tex` |
| `Letra C` | `texto_letra_c_latex.tex`, `tabela_letra_c_latex.tex` |
| `Letra D` | `texto_letra_d_latex.tex`, `tabela_letra_d_latex.tex` |
| `Letra E` | `texto_letras_e_f_latex.tex`, `tabela_alternativas_letra_e_latex.tex` |
| `Letra F` | `tabela_letra_f_latex.tex`, `tabela_letra_f_patamares_latex.tex` |
| `Letra H` | `texto_letra_h_latex.tex`, `tabela_letra_h_latex.tex`, `referencias_letra_h_latex.bib` |

---

## 🚀 Como Reproduzir os Scripts

```powershell
pip install numpy matplotlib

cd "Letra A"; python montar_ybus.py; cd ..
cd "Letra C"; python analisar_letra_c.py; cd ..
cd "Letra D"; python gerar_graficos_letra_d.py; cd ..
cd "Letra E"; python resultados_letra_e.py; cd ..
cd "Letra F"; python resultados_letra_f.py; cd ..
```
