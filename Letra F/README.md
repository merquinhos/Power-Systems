# Letra F — Perfil de Tensão Antes × Depois e Estabilidade de Tensão

**Status:** ✅ **CONCLUÍDO** — todos os resultados foram obtidos no **ANAREDE** (Newton-Raphson + **QLIM**; curvas P-V pelo **Fluxo de Potência Continuado**).

## 🔁 Patamares do item (d) com a estratégia (regra de operação por patamar)
| Carga 7–9 | GD (MW) | Bancos 30/20/30 | V geradores | Vmín / Vmáx antes | Vmín / Vmáx depois |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 25% | 16,67 | desligados | 0,97 pu | 1,030 / **1,069** ❌ | 0,997 / 1,037 ✅ |
| 50% | 33,33 | desligados | 1,00 pu | 1,015 / 1,037 ✅ | 1,018 / 1,045 ✅ |
| 100% | 66,67 | desligados | 1,00 pu | 0,952 / 1,000 ✅ | 0,980 / 1,000 ✅ |
| 125% | 83,33 | ligados | 1,00 pu | **0,893** / 1,000 ❌ | 1,006 / 1,035 ✅ |
| 150% | 100 | ligados | 1,00 pu | **0,807** / 1,000 ❌ | 0,980 / 1,000 ✅ |

## 📈 Curvas P-V (barra 9)
| | Antes | Depois |
| :--- | :---: | :---: |
| Carga inicial → máxima (barras 7–9) | 233,0 → 314,8 MW | 349,5 → 435,1 MW |
| λmáx (em relação ao caso base) | 1,351 | 1,867 |
| Margem em relação a 150% | −9,9% (sem solução) | +24,5% |
| Q do Ger1 no ponto crítico | 122,0 Mvar (limite) | 122,0 Mvar (limite) |

## 📁 Arquivos
| Arquivo | Descrição |
| :--- | :--- |
| `casos_anarede/F1..F4_*.PWF` e `.rel` | Patamares 25, 50, 100 e 125% com a estratégia (o de 150% está na Letra E) |
| `casos_anarede/PV_antes.*`, `PV_depois.*` | Fluxo de Potência Continuado: relatório (`.rel`) e pontos da curva (`.plt`) |
| `tabela_letra_f_latex.tex` | Tensões antes/depois a 150% e indicadores de estabilidade (LaTeX) |
| `tabela_letra_f_patamares_latex.tex` | Vmín/Vmáx por patamar, operação e perdas (LaTeX) |
| `figuras/fig_letra_f_perfil`, `fig_letra_f_patamares`, `fig_letra_f_pv` | Figuras do artigo |
| `resultados_letra_f.py` | Gera tabelas e figuras a partir dos `.rel` e `.plt` (não calcula fluxo) |

O texto do artigo está em `../Letra E/texto_letras_e_f_latex.tex`.

## ▶️ Como regenerar
```powershell
cd "Letra F"
python resultados_letra_f.py
```
