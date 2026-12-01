# N2 — Entrega final do projeto AMS

**Cicero Hildenberg Lima De Oliveira**  
D3 — Matemática e Estatística para Inteligência Artificial

O [protocolo de avaliação](protocolo-avaliacao.md) documenta as métricas,
a unidade experimental, o conjunto de casos, o procedimento pareado,
o tamanho de amostra, as regras para adoção e os riscos da medição.
A [comparação pareada executada](notebooks/04-comparacao-pareada.ipynb)
reusa os 60 casos da AO1 e inclui o teste exato, os intervalos e as figuras.
O arquivo de [correlação e causalidade](correlacao-e-causalidade.md) da AO1
também integra esta entrega.

| Resultado | Diferença B − A | IC 95% |
| --- | ---: | ---: |
| Acurácia balanceada | +41,19 p.p. | [+32,67; +47,73] p.p. |
| Taxa de acerto | +16,67 p.p. | [+3,33; +30,00] p.p. |

Dos 20 pares discordantes, 15 favoreceram B e cinco favoreceram A
(McNemar exato, bilateral, p = 0,041389). O ensaio usa casos sintéticos. A
conclusão é priorizar B para validação independente, com atenção aos
falsos positivos.

## Publicação e conferência

1. Adicione os arquivos deste pacote ao repositório já usado na AO1,
   preservando os caminhos. O `protocolo-avaliacao.md` deve ficar na raiz.
   O `acertos.csv` e o `casos-60.csv` são os mesmos da AO1.
2. Com as dependências da AO1 e o pytest disponíveis, rode da raiz
   `python scripts/conferir-entrega.py`. Para recalcular as análises, execute
   as células do notebook `04-comparacao-pareada.ipynb`.
3. Abra o notebook no GitHub para conferir a visualização e cole o link
   do repositório público na tarefa **N2 — entrega final** do Moodle.
