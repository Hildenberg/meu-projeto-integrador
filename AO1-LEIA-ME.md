# AO1 — Estatística sobre o agente AMS

**Cicero Hildenberg Lima De Oliveira**  
D3 — Matemática e Estatística para Inteligência Artificial

A atividade compara, em 60 casos rotulados e pareados, o alerta de falha da linha de base da D2 (A) com uma árvore de decisão multivariada (B). Foram mantidos os 30 casos da D2 e incluídos 30 novos casos do AI4I 2020, com proveniência registrada e desfechos preservados. A árvore foi ajustada com 9.770 registros separados do conjunto de avaliação.

| Resultado nos 60 casos | A | B |
| --- | ---: | ---: |
| Acertos | 44/60 | 54/60 |
| Sensibilidade | 0,00% | 93,75% |
| Especificidade | 100,00% | 88,64% |
| Acurácia balanceada | 50,00% | 91,19% |

A variante B detectou 15 das 16 falhas e produziu cinco falsos positivos. O ganho observado na acurácia balanceada foi de 41,19 pontos percentuais. A inferência é didática e condicionada à amostra sintética. O notebook discute a incerteza, a latência e o tamanho de amostra.

## Arquivos da atividade

| Arquivo | Conteúdo |
| --- | --- |
| [casos-60.csv](casos-60.csv) | Leituras, rótulos e origem dos 60 registros, em ordem fixa |
| [ao1.py](ao1.py) | Seleção dos casos, ajuste da variante B, medição e geração dos CSVs |
| [acertos.csv](acertos.csv) | Um par de acertos binários por caso, na mesma ordem de `casos-60.csv` |
| [notebooks/03-estatistica.ipynb](notebooks/03-estatistica.ipynb) | Notebook executado com AED, pareamento, latência, intervalos e dimensionamento |
| [correlacao-e-causalidade.md](correlacao-e-causalidade.md) | Item 4 da AO1, previsto para a etapa junto com a N2 |
| [d3_ao1/dados/PROVENIENCIA.md](d3_ao1/dados/PROVENIENCIA.md) | Atribuição dos dados e regras de seleção |
| `d3_ao1/` | Cópia da linha de base da D2, insumos e os dois módulos estatísticos do kit do E4 |

## Reproduzir

Abra um terminal na raiz que contém `ao1.py`. Instale as dependências e execute:

```powershell
python -m pip install -r requirements-ao1.txt
python ao1.py
```

Para repetir a análise, abra `notebooks/03-estatistica.ipynb` em Jupyter ou em um editor com suporte a notebooks e execute todas as células. Use o mesmo ambiente Python. A latência é medida novamente a cada execução.

## Enviar

1. Extraia o ZIP e adicione **o conteúdo** à raiz do repositório público do projeto AMS, junto ao material da D2. Assim, `acertos.csv` e a pasta `notebooks` ficam diretamente na raiz.
2. Confirme no GitHub que os arquivos foram publicados e que o notebook abre com as saídas visíveis.
3. Na atividade **AO1 — entrega** do Moodle, clique em **Adicionar envio**, cole a URL do repositório e confirme o envio. Guarde a mesma URL para a N2, que terá entregáveis adicionais.
