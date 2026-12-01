# Torque e rotação no AMS — AO1, item 4

**Cicero Hildenberg Lima De Oliveira**

## Associação observada

Nos 60 casos da AO1, a correlação de Pearson entre torque e rotação foi **−0,838** e a de Spearman foi **−0,927**. Na amostra, registros com mais torque tendem a ter rotação menor. A associação permanece negativa ao separar os tipos de produto: L (−0,886, 35 registros), M (−0,853, 18 registros) e H (−0,944, 7 registros), usando Pearson. O gráfico e a conta estão no notebook. O grupo H é pequeno, então seu coeficiente deve ser interpretado com cautela.

## Duas explicações plausíveis para a associação

**1. Regime de operação como causa comum.** O ponto de operação, determinado por carga, modo de controle ou demanda de potência, pode influenciar simultaneamente o torque e a velocidade. Registros de um regime de carga alta podem exibir mais torque e menos rotação, enquanto registros de outro regime mostram o oposto. Um exemplo de restrição comum é a operação em faixa estreita de potência mecânica, em que o produto do torque pela velocidade angular tende a variar menos que cada grandeza isoladamente. Separar por tipo de produto reduz uma possível fonte de mistura, mas não controla carga, modo de controle ou potência requerida.

**2. Viés de seleção dos casos.** A amostra da AO1 foi enriquecida para conter 16 falhas em 60 registros. A seleção original da D2 também preservou casos extremos por desenho. Se determinados pares de torque e rotação aparecem mais entre os registros de falha ou entre os extremos, a amostra passa a dar mais peso a essas combinações que a base integral. Esse mecanismo pode alterar a força da correlação observada, mesmo que nenhuma intervenção sobre o torque tenha sido realizada.

## Implicação para o projeto

A associação justifica estudar as leituras em conjunto ao avaliar alertas. A potência mecânica estimada é uma forma de representar esse agrupamento de leituras na variante B. Para investigar causalidade, eu compararia primeiro as correlações na base integral e por regime de operação. Depois seriam necessários dados com registros de carga, comandos de controle e sequência temporal. Os dados sintéticos usados aqui não permitem atribuir a uma intervenção sobre torque ou rotação o efeito observado entre registros.

Fonte: [AI4I 2020 Predictive Maintenance Dataset](https://doi.org/10.24432/C5HS5C), UCI. Resultados no [notebook da AO1](notebooks/03-estatistica.ipynb).
