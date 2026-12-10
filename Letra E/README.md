# Letra E — Estratégia de Melhoria para o Pior Cenário (cargas 7, 8 e 9 em 150%)

**Status:** ✅ **CONCLUÍDO** — todos os resultados foram obtidos no **ANAREDE** (Newton-Raphson + **QLIM**).

## 🔎 Resultado
| Alternativa (150%) | Resultado no ANAREDE |
| :--- | :--- |
| Sem mitigação, **com** limite de reativos | ❌ não converge (sem ponto de operação) |
| Capacitores 30/20/30 Mvar (barras 7/8/9) | ❌ V9 = 0,912 pu · Trafo 1-3 = 123,8% · Ger1 = 355,6 MW |
| 2º circuito da LT 3-8 | ❌ diverge (Ger1 atinge o limite de reativos) |
| Nova LT 3-9 (até a barra de pior tensão) | ❌ Vmin = 0,923 pu · Trafo 1-3 = 121,8% · Ger1 = 347,8 MW |
| GD 100 MW na barra 9 | ❌ V9 = 0,900 pu |
| **GD 100 MW + capacitores 30/20/30 Mvar** | ✅ V entre 0,980 e 0,997 pu · Trafo 1-3 = 82,5% · LT 3-8 = 76,0% · Ger1 = 246,5 MW · perdas 17,4 → 5,0 MW |

Motivo central: com o Ger2 fixo em 100 MW, o Ger1 precisaria gerar ~350 MW (máximo de 250 MW). Só geração perto da carga resolve; os capacitores corrigem a tensão.

## 📁 Arquivos
| Arquivo | Descrição |
| :--- | :--- |
| `STB9_ALL150.PWF` / `ALL_150_QLIM_nao_convergente.rel` | Pior cenário com QLIM → não converge |
| `casos_anarede/E1..E4_*.PWF` e `.rel` | Alternativas isoladas (capacitores, LT 3-8, GD, LT 3-9), entrada e relatório do ANAREDE |
| `STB9_ALL150_MITIGADO.PWF` / `RBAR_RLIN_ALL150_MITIGADO.rel` | Estratégia adotada (GD + capacitores) |
| `tabela_alternativas_letra_e_latex.tex` | Tabela do artigo em LaTeX (gerada a partir dos `.rel`) |
| `figuras/fig_letra_e_carregamento` | Carregamento e perdas por circuito, antes × depois |
| `texto_letras_e_f_latex.tex` | **Texto em LaTeX das letras E e F para o artigo** |
| `ler_anarede.py` | Lê os relatórios `.rel` e as curvas `.plt` do ANAREDE (não calcula fluxo) |
| `resultados_letra_e.py` | Gera a tabela e a figura a partir dos `.rel` |
| `fluxo_stb9.py` | Fluxo de carga Newton-Raphson programado em Python (para o anexo "códigos programados"); usado só para conferir o ANAREDE |

## ▶️ Como regenerar tabela e figura
```powershell
pip install numpy matplotlib
cd "Letra E"
python resultados_letra_e.py
```
