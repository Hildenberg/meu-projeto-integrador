# Proveniência dos casos da AO1

**Fonte de referência:** Matzka, Stephan (2020). *AI4I 2020 Predictive Maintenance Dataset*. UCI Machine Learning Repository. [DOI 10.24432/C5HS5C](https://doi.org/10.24432/C5HS5C). Licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

O arquivo integral `ai4i2020.csv` (10.000 linhas) foi extraído de `data/raw/ai4i2020.csv` no pacote `D3-projeto-padrao.zip` do Moodle. A base é sintética e representa um cenário de manutenção preditiva. O rótulo binário é `Machine failure`. As colunas de modos de falha ficaram fora dos preditores, assim como UDI e identificador do produto.

| Componente | Seleção e papel |
| --- | --- |
| 30 casos da D2 | Preservados na ordem original. Cada UDI, leitura e desfecho foi conferido com o arquivo integral. São 8 falhas e 22 registros sem falha. |
| 30 casos adicionais | Sorteio estratificado, sem reposição, entre registros que não pertencem à amostra de 200 linhas da D1. Foram sorteados 8 positivos e 22 negativos, com NumPy e semente 20261201. |
| Ajuste da variante B | 9.770 registros obtidos excluindo os 200 da D1 e as 30 linhas novas de avaliação. O treino contém 323 falhas. Todos os 60 UDIs de avaliação estão fora do treino. |

As transformações em `casos-60.csv` foram seleção, renomeação de colunas e registro de proveniência. Leituras e desfechos originais foram preservados. A proporção de positivos foi fixada para avaliação. O conjunto de 60 permite comparação didática das variantes e não estima a prevalência de falha em campo.

Os dois módulos em `d3_ao1/comum/` são do kit da disciplina D3, Laboratório 06. A avaliação usa uma cópia da implementação da linha de base entregue na D2 em `d3_ao1/baseline_d2.py`.
