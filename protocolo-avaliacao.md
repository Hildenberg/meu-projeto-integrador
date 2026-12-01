# Protocolo de avaliação do projeto AMS

**Projeto:** Assistente de Manutenção Segura (AMS) — D3 · **Autor:** Cicero Hildenberg Lima De Oliveira

Este protocolo fixa o procedimento para as próximas avaliações do AMS. O resultado da D3, registrado na seção 7, é a comparação já executada dos 60 casos da AO1 e serve de referência para o Contrato de Entrada da D4.

## 1. Métrica primária

<!-- Definição operacional exata. As três perguntas: COMO se calcula
(a fórmula ou o procedimento, sem ambiguidade), SOBRE QUAL conjunto,
e O QUE conta como sucesso. "Dar boas respostas" não é métrica. -->

A métrica primária é a **acurácia balanceada**:

`AB = 0,5 × [VP/(VP+FN) + VN/(VN+FP)]`.

Um caso é positivo quando o AI4I traz `Machine failure = 1`. Alerta 1
é o parecer de risco alto. Alerta 0 é o parecer de risco baixo ou médio.
O acerto é a concordância entre alerta e rótulo. Ausência de resposta,
abstenção, tempo limite e saída inválida contam como erro na classe de
referência. Mantenho esses casos nos denominadores e reporto suas
quantidades separadamente. Com uma classe ausente, AB é indefinida.

A avaliação atual usa os 60 registros do item 4. As metas da D2 são
AB ≥ 80% e sensibilidade ≥ 90%, simultaneamente. A métrica mede a
predição binária de falha no recorte tabular. A qualidade de um parecer
completo para uma ordem de serviço exige avaliação própria com técnicos.

## 2. Métricas secundárias

<!-- CUSTO por caso (o que entra na conta: tokens? chamadas de
ferramenta? horas de máquina? — declare a unidade e como se mede),
LATÊNCIA por percentis (p50 e p95 — como medida, sobre quantas
invocações), e UMA métrica de qualidade específica do seu domínio.
A D4 usa exatamente estas definições dela: definição vaga aqui produz
comparação inútil lá. -->

| Métrica secundária | Definição operacional |
| --- | --- |
| **Custo variável por caso (R$/caso)** | Some chamadas de modelo, ferramentas e serviços cobrados, incluindo tentativas que falharam. Para cada chamada, some tokens de entrada e de saída vezes suas tarifas, e adicione taxas por chamada. Converta em reais com a taxa da cobrança e registre a data, a moeda e o modelo. Divida o total pelo número de casos enviados. Se a D4 medir energia incremental local, acrescente energia em kWh acima do consumo em repouso vezes a tarifa em R$/kWh, com escopo declarado. Registre custos fixos de infraestrutura e revisão humana em campos separados. |
| **Latência p50 e p95 (s/caso)** | Meça com relógio monotônico, desde o recebimento da entrada até o parecer final ou o encerramento por falha. Inclua validação, ferramentas, LLM e retentativas quando fizerem parte do caminho. Fixe concorrência e estado de cache antes da coleta. Calcule ambos os percentis das latências observadas, incluindo os tempos limite, e reporte quantos ultrapassaram ou atingiram o orçamento de 300 s, distinguindo estouros de falhas por tempo limite. |
| **Sensibilidade a falhas** | Calcule VP/(VP+FN) entre os casos de referência positivos. Conte falso negativo quando a falha não é sinalizada, inclusive se o parecer estiver ausente. Meta da D2 ≥ 90%. Acompanhe a taxa de falsos positivos para estimar a carga de revisão técnica. |

Nesta D3, A e B executaram localmente sem serviços cobrados: **R$ 0,00
por caso em chamadas externas**. Energia, infraestrutura e revisão humana
ficaram fora dessa medição. A latência disponível corresponde ao núcleo
local (3.000 invocações por variante, 50 passagens por 60 casos, uma
invocação por vez). Seus p50 e p95 em microssegundos estão no
[notebook da AO1](notebooks/03-estatistica.ipynb). O tempo de ponta a ponta
e o custo da execução integrada serão medidos com a instrumentação da D4.

## 3. Unidade experimental e não determinismo — SEÇÃO OBRIGATÓRIA

<!-- Este protocolo adota a escolha declarada da disciplina. As três
declarações abaixo FICAM no documento — o que você preenche é a
resposta de cada pergunta, depois de cada declaração. -->

- **A unidade experimental é o caso de teste.** Repetições da mesma
  entrada são combinadas numa métrica por caso antes de qualquer teste.
- **Como as repetições são combinadas** — média ou maioria — e quantas
  execuções por caso, com temperatura e semente declaradas.
- **Pseudorreplicação é falha fatal**: declarar 60 casos × 5 execuções
  como 300 observações infla os graus de liberdade e valida melhorias
  que são ruído.

Perguntas a responder: o que é um caso no SEU projeto, e por que os
casos são independentes entre si (ou onde deixam de ser — casos sobre o
mesmo documento não são independentes)? Quantas execuções por caso, com
qual temperatura e qual semente? Por média ou por maioria, e por quê?

Na D3, um caso é **um registro distinto identificado por UDI**, com um
vetor de sensores e um rótulo. O estado é reiniciado a cada caso. Tratamos
os 60 UDIs como unidades separadas para este exercício. A base de replicação
não traz informação suficiente para comprovar independência entre regimes
ou leituras relacionadas. Em dados operacionais, registros do mesmo
equipamento na mesma intervenção ou episódio devem permanecer no mesmo
grupo, tanto na divisão de dados quanto na análise por reamostragem.

Nesta entrega há **uma execução determinística de decisão por caso por
variante** para calcular acertos, sem LLM e com temperatura não aplicável.
A semente da seleção e do ajuste da árvore B é `20261201`. As 50 passagens
cronometradas por variante servem à medição de latência.

Se houver LLM ou outra fonte de variabilidade em uma próxima versão, o
padrão inicial será fazer **cinco execuções por caso por versão** com
temperatura 0, quando disponível, e plano de sementes
`20261201` a `20261205`, quando suportado. Registre versão do modelo,
respostas inválidas e qualquer parâmetro indisponível. O alerta do caso
será a **maioria dos cinco pareceres**. Sem três votos válidos
concordantes, classifique como abstenção e conte o caso como erro. A
maioria preserva uma decisão binária por UDI e sustenta o teste pareado.

## 4. Conjunto de avaliação

<!-- Quantos casos hoje, como foram construídos (de onde vieram as
entradas, quem rotulou, o que conta como rótulo correto), como será
ampliado na D7. QUAL arquivo é o conjunto de espera — o que só se olha
no fim — e como você evita vazamento (nenhum ajuste de variante
olhando o conjunto de teste). -->

[casos-60.csv](casos-60.csv) contém 30 casos da D2 e 30 casos sorteados por
classe para a AO1. São 16 falhas e 44 registros sem falha. O rótulo vem de
`Machine failure` no AI4I 2020 sintético e foi preservado. A árvore B foi
treinada em 9.770 outras linhas, excluindo toda a amostra de 200 da D1
e os 30 registros novos. O avaliador usa UDI para conferência. Nenhum
identificador, rótulo ou indicador de modo de falha entra no preditor.

**Conjunto de espera:** reservar a próxima coleta independente em
`dados/espera-d7.csv`, com manifesto de origem, versão e hash. O arquivo
está planejado para a D7 e ainda precisa ser constituído. A base atual
não permite declarar como novo teste cego registros já usados em treino,
na exploração da D1 ou na AO1. Separe treino, desenvolvimento e espera
antes de ajustar qualquer nova variante. Use divisão por equipamento ou
episódio e por período quando existirem essas chaves. Abra a espera uma
vez, depois de congelar variantes, limiares e procedimento de comparação.

**Ampliação na D7:** fazer uma coleta piloto nova, fora da espera, para
estimar discordância em falhas e não falhas. O dimensionamento inicial
de acerto simples é 352 pares se a correlação de acertos for 0,70. Planeje
capacidade para cerca de 810 se a correlação for 0,30. Use o piloto para
determinar as cotas por classe para AB e preserve o conjunto de espera
do ajuste. Para dados operacionais, documente o critério de falha e faça
revisão independente de rótulos ambíguos. A composição deliberadamente
enriquecida em falhas não estima sua prevalência na planta.

[Proveniência e seleção](d3_ao1/dados/PROVENIENCIA.md)

## 5. Procedimento de comparação

<!-- Qual teste estatístico você usa para comparar duas versões. Pareado
(as duas versões sobre os MESMOS casos — o padrão da disciplina) ou não.
Nível de significância. Como reporta o tamanho de efeito (a diferença em
pontos percentuais) e o intervalo de confiança (por reamostragem, com a
semente). Lembre: com menos de 25 pares discordantes, o teste pareado é
o binomial exato. -->

Execute A e B nos mesmos casos, com a mesma entrada e um único resultado
por UDI. Guarde as duas colunas binárias em [acertos.csv](acertos.csv), na
ordem do arquivo de casos. Para acerto simples, use **McNemar bilateral,
α = 0,05**, na forma binomial exata com menos de 25 pares discordantes e
a aproximação qui-quadrado do kit a partir de 25. Reporte a tabela 2×2,
as discordâncias que favorecem cada lado e o p-valor. Esse teste se
refere à proporção de acertos na amostra, com sua composição de classes.

Para a métrica primária, reporte **AB(B) − AB(A)** em pontos percentuais
com intervalo de confiança percentil de 95%, usando 10.000 reamostragens
pareadas dentro de cada classe. Em cada réplica, combine com peso
1/2 a média das diferenças nos positivos e nos negativos. Use semente
`20261210` para a classe negativa e `20261211` para a positiva. Reporte
também a diferença no acerto simples com bootstrap pareado global e
semente `20261212`. Em dados agrupados, reamostre a unidade independente
de coleta. O anexo executado contém as duas análises.

## 6. Tamanho de amostra necessário

<!-- Qual é a melhoria MÍNIMA de interesse do projeto (em pontos
percentuais), e quantos casos ela exige com poder de 80% e significância
de 5% — com o kit da disciplina (`comum/amostra.py`, função
`casos_para_diferenca`), nos dois desenhos. A implicação: o que esta
conta diz sobre as afirmações que o tamanho atual do seu conjunto
sustenta. -->

Melhoria mínima de interesse **+5 p.p.**. Com o kit
`casos_para_diferenca(0.05, taxa_base=44/60, poder=0.80,
significancia=0.05, correlacao=0.70)`, a conta de **acerto simples**
resulta em **352 casos pareados**, com 704 invocações em duas versões,
ou **1.150 casos por grupo** no desenho independente (2.300 no total).
A taxa da A observada é 73,33%. A correlação 0,70 é hipótese do kit,
não um valor estimado para uma futura versão. Com correlação 0,30,
a necessidade sobe a 810 pares.

No cenário de referência, 60 pares dão cerca de **20,7% de poder para
+5 p.p.**. O ganho grande encontrado nesta D3 é compatível com o baixo
poder para ganhos pequenos. Para dimensionar o ganho de 5 p.p. em
acurácia balanceada, planeje separadamente a discordância e o tamanho
da amostra em positivos e negativos. O resultado para acerto simples
serve para planejamento preliminar do volume, sujeito à revisão com o
piloto da D7.

## 7. Critério de decisão

<!-- A FRASE que define quando uma versão nova substitui a anterior. No
formato da frase de conclusão: (1) a diferença observada, com a unidade;
(2) o intervalo, com o nível de confiança; (3) sobre quantos casos, e
como foram obtidos; (4) o que isso permite ou não permite decidir. O
desfecho "o intervalo inclui o zero" tem ação própria no seu critério:
não trocar — e decidir se vale ampliar o conjunto. -->

Uma versão candidata pode substituir a referência na avaliação do
projeto quando a diferença de AB no conjunto de espera for favorável
e o limite inferior do IC de 95% atingir **+5 p.p.**, com AB ≥ 80%,
sensibilidade ≥ 90%, orçamento de latência atendido e custo por caso
dentro do teto acordado antes da comparação. Antes de uma adoção,
avalie os falsos positivos com o responsável técnico. Se o IC incluir
zero ou ganhos abaixo do mínimo de interesse, mantenha a referência
e avalie a necessidade de ampliar a amostra. Se o IC for inteiramente
desfavorável, mantenha a referência e investigue os erros da candidata.

**Conclusão desta D3.** B ganhou **41,19 p.p. de acurácia balanceada**
em relação a A, **IC 95% [+32,67; +47,73] p.p.**, em 60 casos pareados
do AI4I sintético (30 da D2 e 30 sorteados por classe para a AO1).
O resultado sustenta priorizar B para validação independente. B
detectou 15 de 16 falhas e gerou cinco falsos positivos. No acerto
simples, B ganhou **16,67 p.p.**, **IC 95% [+3,33; +30,00] p.p.**,
e o teste de McNemar exato resultou em **p = 0,041389**. A composição
de classes e o histórico de uso da base limitam a conclusão. O
ensaio não fundamenta substituir o procedimento de manutenção.

[Comparação executada](notebooks/04-comparacao-pareada.ipynb)

## 8. Riscos de medição conhecidos

<!-- O que pode fazer o SEU número mentir. Os que a disciplina ensinou:
variantes tímidas (diferença real menor que o ruído), vazamento de
conjunto de teste (ajustar olhando o teste invalida a medição),
comparações múltiplas (testar 20 variantes e escolher a melhor fabrica
um vencedor por acaso), pseudorreplicação, latência reportada por média.
Quais valem para o seu projeto, e o que você faz a respeito de cada um. -->

| Risco de medição | Controle |
| --- | --- |
| Vazamento e ajuste depois de olhar o teste | Exclua o conjunto de espera de treino, seleção de variáveis, limiares e recuperação. Versione entradas, código e modelo. |
| Variantes muito parecidas ou comparações múltiplas | Declare antes a variante, o ganho de interesse e a hipótese. Limite comparações confirmatórias e ajuste o nível, por exemplo com Holm, se houver várias hipóteses predefinidas. |
| Pseudorreplicação e dependência entre registros | Consolide repetições por caso e preserve grupos operacionais. Conte casos ou grupos independentes, nunca invocações repetidas. |
| Latência escondida pela média ou por exclusão de falhas | Reporte p50, p95, tempos limite e condições de execução. Compare sob a mesma carga e política de retentativas. |
| Base sintética, desbalanceamento e viés de seleção | Use AB e sensibilidade, reporte a composição da amostra e valide com casos independentes. Analise os erros por origem, produto e modo de operação. |
| Associação confundida com causalidade | Examine estratos e preserve o registro de procedência. A associação torque–rotação orienta a análise de atributos. Testar efeito de uma intervenção exige um desenho próprio e dados apropriados. |

**Vínculo com álgebra e cálculo.** A B representa cada leitura como
vetor de atributos e acrescenta ΔT e potência (P = 2π × torque × rpm/60).
A árvore usa partições gulosas por impureza, sem descida de gradiente.
Num modelo diferenciável futuro, a descida de gradiente atualizaria
parâmetros pela derivada de uma perda, como a entropia cruzada, calculada
no treino. Para embeddings de ordens de serviço, a similaridade de
cosseno é o produto escalar dos vetores normalizados. Ela pode ajudar
a detectar ordens quase duplicadas e mantê-las no mesmo grupo. A
normalização e o índice de recuperação devem ser definidos fora
da espera, e o valor disso deve ser avaliado pelo ganho pareado do AMS.

[Análise de correlação e causalidade](correlacao-e-causalidade.md)

---
