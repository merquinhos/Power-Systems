# Letra A — Matriz Admitância de Barra ($\mathbf{Y}_{\text{bus}}$)

**Status:** ✅ **CONCLUÍDO**

> **Enunciado:** *a) Obter a matriz admitância de barra (Ybus).*

---

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `montar_ybus.py` | Script Python que lê diretamente os parâmetros de barras (`DBAR`), linhas/transformadores (`DLIN`) e base (`DCTE`) do arquivo mestre `../STB9_BASE.PWF`, calcula todas as admitâncias série ($y_{km}$) e shunts ($\frac{jb_{sh}}{2}$), monta a matriz $\mathbf{Y}_{\text{bus}}$ $9 \times 9$ em pu e verifica a simetria ($\mathbf{Y}_{\text{bus}} = \mathbf{Y}_{\text{bus}}^T$). |
| `ybus_latex.tex` | Tabelas prontas em formato IEEE (`table*`) com a parte real ($\mathbf{G}$) e imaginária ($\mathbf{B}$) da matriz $\mathbf{Y}_{\text{bus}}$ para colar direto no Overleaf. |

---

## ✅ O que já foi feito
- [x] Implementação e validação do script `montar_ybus.py` integrado ao `../STB9_BASE.PWF`.
- [x] Verificação matemática (simetria, teorema da soma das linhas igual aos shunts capacitivos e reprodução exata dos fluxos do ANAREDE).
- [x] Exportação das tabelas LaTeX em `ybus_latex.tex`.

## 📌 O que falta
* **Nada na parte técnica/simulação.** Apenas colar `ybus_latex.tex` na seção de resultados do artigo e incluir `montar_ybus.py` no Anexo (conforme Instrução 2).
* *Observação metodológica para o texto:* O ANAREDE utiliza a $\mathbf{Y}_{\text{bus}}$ internamente durante o `EXLF`, porém não possui relatório de saída para imprimi-la diretamente; por isso ela é obtida programaticamente a partir do mesmo arquivo `.PWF` validado no software.

## ▶️ Como executar
```powershell
python montar_ybus.py
```
