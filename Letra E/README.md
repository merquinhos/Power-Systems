# Letra E — Estratégia de Melhoria para o Pior Cenário (`150%` Simultâneo)

**Status:** ✅ **CONCLUÍDO** *(falta só rodar os dois `.PWF` no ANAREDE e exportar os `.rel`)*

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `STB9_ALL150.PWF` | Pior cenário (cargas 7, 8 e 9 em 150%), sem mitigação. |
| `STB9_ALL150_MITIGADO.PWF` | Pior cenário + **GD de 100 MW na barra 9** (campo `Pg` da barra PQ) + **bancos de capacitores de 30/20/30 Mvar nas barras 7/8/9** (campo `Sh`). |
| `fluxo_stb9.py` | Fluxo de carga Newton-Raphson que lê o `.PWF`. Reproduz o ANAREDE (caso base e ALL_150) com erro < 0,001 pu. Usado para testar as alternativas. |
| `letra_e.py` | Compara as alternativas, gera os `.PWF`, a tabela e a figura, e faz as verificações de manobra, carga leve e perda da GD. |
| `tabela_alternativas_letra_e.tex` | Tabela das 8 alternativas avaliadas (valores que violam limites em vermelho; requer `xcolor` e `graphicx`). |
| `figuras/fig_letra_e_carregamento.(pdf/png)` | Carregamento e perdas por circuito, antes × depois. |
| `texto_letras_e_f.tex` | Texto pronto das Letras E e F para a seção de Resultados do artigo (inclui as figuras e chama as duas tabelas com `\input`). |
| `resultados_letra_e.json`, `saida_letra_e.txt` | Resultados numéricos (o `.json` é lido pela Letra F). |

## 🔎 Principais resultados
* **ALL_150 do ANAREDE (Letra D) foi rodado sem limite de reativos:** Ger2 = 117,8 Mvar (> 96) e Ger1 = 178,7 Mvar (> 122) e 358,9 MW (> 250). **Com `QLIM` o caso não converge** — está além do ponto de colapso de tensão (λmax = 1,456).
* Só capacitores corrigem a tensão, mas o Trafo 1-3 continua em ~119% e o Ger1 acima de 350 MW. 2º circuito 3-8 não alivia o trafo.
* **Solução adotada (GD 100 MW B9 + 30/20/30 Mvar):** V entre 0,980 e 0,997 pu; Ger1 = 246,5 MW / 23,7 Mvar; Ger2 = 7,9 Mvar; Trafo 1-3 = 82,5%; LT 3-8 = 76,0%; perdas 17,4 → 5,0 MW.
* Manobra de um banco: ΔV máx = 4,9% (< 10%, obs. viii do Adendo I). Em carga leve os bancos devem ser desligados (1,176 pu se ligados).

## ▶️ Como reproduzir
```powershell
pip install numpy matplotlib
cd "Letra E"
python letra_e.py
```
Se o ANAREDE não aceitar geração (`Pg`) em barra PQ, modele a GD como redução de carga na barra 9: `Pl = 12,5 MW` em vez de `112,5` e `Pg` vazio (resultado idêntico).

No ANAREDE: abrir `STB9_ALL150_MITIGADO.PWF`, rodar `FP` com `NEWT` e **`QLIM`**, e salvar `RBAR`/`RLIN` nesta pasta. Rodar também `STB9_ALL150.PWF` com `QLIM` para registrar a não convergência.
