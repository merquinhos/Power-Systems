# Letra H — Pesquisa Detalhada sobre Dispositivos FACTS e Equipamentos de Subestação

**Status:** ✅ **CONCLUÍDO**

> **Enunciado:** *h) Faça uma pesquisa detalhada, analisando a aplicação prática dos dispositivos FACTS para controle e operação de LT e subestação, além de mostrar os equipamentos que são instalados em subestação para este objetivo.*

---

## 📁 Arquivos desta Pasta

| Arquivo | Descrição |
| :--- | :--- |
| `gerar_figuras_letra_h.py` | Gera os diagramas esquemáticos das principais topologias FACTS e da arquitetura física dos equipamentos instalados em subestação. |
| `figuras/fig_letra_h_topologias_facts.(pdf/png)` | Esquema comparativo das 4 topologias principais: **SVC**, **STATCOM**, **TCSC** e **UPFC**. |
| `figuras/fig_letra_h_subestacao_equipamentos.(pdf/png)` | Arquitetura física de subestação FACTS dividida em: **Pátio de Alta Tensão (AT)**, **Sala de Válvulas / Eletrocentro** e **Sala de Controle e Proteção (fibra óptica / SCADA / PMU)**. |
| `tabela_letra_h_latex.tex` | Tabela comparativa pronta em LaTeX (IEEE) reunindo conexão, eletrônica, variáveis controladas, equipamentos na subestação e aplicações práticas. |
| `texto_letra_h_latex.tex` | Subseção completa em LaTeX pronta para o Overleaf, conectando a teoria com aplicações reais no SIN (ex.: TCSC da Interligação Norte–Sul 500 kV e STATCOM/SVC) e com os fenômenos observados no STB-9. |
| `referencias_letra_h_latex.bib` | Referências bibliográficas em formato BibTeX prontas para o artigo. |

---

## ✅ O que já foi feito
- [x] Levantamento técnico sobre dispositivos FACTS em derivação (`SVC`, `STATCOM`), série (`TCSC`, `SSSC`) e híbridos/defasadores (`UPFC`, `TCPAR`).
- [x] Mapeamento prático para LTs e subestações (incluindo experiência brasileira no SIN e relação direta com os problemas do STB-9).
- [x] Levantamento completo dos equipamentos instalados em subestação (pátio AT, sala de válvulas/arrefecimento e controle por fibra óptica).
- [x] Figuras esquemáticas, tabela comparativa, texto LaTeX e `.bib` prontos para o Overleaf.

## 📌 O que falta
* **Nada.** Item 100% finalizado (basta subir os PDFs de `figuras/` e incluir `texto_letra_h_latex.tex`, `tabela_letra_h_latex.tex` e `referencias_letra_h_latex.bib` no Overleaf).

## ▶️ Como regenerar as figuras
```powershell
pip install matplotlib
cd "Letra H"
python gerar_figuras_letra_h.py
```
