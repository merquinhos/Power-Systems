# Letra F — Comparativo Antes × Depois e Análise de Estabilidade de Tensão

**Status:** ✅ **CONCLUÍDO**

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `curvas_stb9.py` | Curvas P-V (continuação parametrizada por V9, passa pelo "nariz") e Q-V (compensador fictício na barra 9), com limite de 96 Mvar do Ger2. |
| `letra_f.py` | Gera as três figuras e as tabelas. Usa `../Letra E/fluxo_stb9.py` e `../Letra E/resultados_letra_e.json` (rodar a Letra E antes). |
| `figuras/fig_letra_f_perfil` | Perfil de tensão nas 9 barras, antes × depois, com a faixa 0,95–1,05 pu. |
| `figuras/fig_letra_f_pv` | Curvas P-V da barra 9 (carga das barras 7–9 escalonada). |
| `figuras/fig_letra_f_qv` | Curvas Q-V da barra 9 no cenário de 150%. |
| `tabela_letra_f.tex` | Tensões antes/depois e indicadores de estabilidade. |

## 🔎 Principais resultados
| Indicador | Antes | Depois |
| :--- | :---: | :---: |
| λmax (cargas 7–9) | 1,456 | 1,964 |
| Margem em relação a 150% | −2,9% (sem solução) | +30,9% |
| λ em que o Ger1 atinge 250 MW | 1,08 | 1,51 |
| Mínimo da curva Q-V (barra 9) | +10,8 Mvar (déficit) | −87,5 Mvar (reserva) |
| V9 em 150% | 0,807 pu* | 0,992 pu |

⚠️ A margem de 30,9% é de **estabilidade de tensão** (Ger1 sem limite, como no ANAREDE). Em potência ativa, o Ger1 chega a 250 MW em λ ≈ 1,51, logo crescer além de 150% exige geração adicional — isso está explicado no texto.

\* solução do ANAREDE sem limite de reativos; com o limite não há ponto de operação.

## ▶️ Como reproduzir
```powershell
cd "Letra F"
python letra_f.py
```
