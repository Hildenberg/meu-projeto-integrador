"""Gera casos-60.csv e acertos.csv para a AO1 do AMS."""
from __future__ import annotations

import csv
import math
from pathlib import Path
from time import perf_counter_ns

import numpy as np
from sklearn.tree import DecisionTreeClassifier

from d3_ao1.baseline_d2 import CAMPOS, Estado, decidir


RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "d3_ao1" / "dados"
SEMENTE = 20261201
COLUNAS = (
    "udi", "maquina", *CAMPOS, "falha", "categoria", "motivo_selecao", "origem"
)
CHAVES_FONTE = {
    "udi": "UDI", "maquina": "Product ID", "tipo": "Type",
    "temperatura_ar": "Air temperature [K]",
    "temperatura_processo": "Process temperature [K]",
    "rotacao": "Rotational speed [rpm]", "torque": "Torque [Nm]",
    "desgaste": "Tool wear [min]", "falha": "Machine failure",
}


def ler_csv(caminho):
    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def preparar_casos():
    """Preserva os 30 casos da D2 e fixa mais 30 antes da avaliação."""
    todos = ler_csv(DADOS / "ai4i2020.csv")
    fonte = {
        int(linha["UDI"]): {campo: linha[nome] for campo, nome in CHAVES_FONTE.items()}
        for linha in todos
    }
    explorados = {int(linha["UDI"]) for linha in ler_csv(DADOS / "amostra-200-d1.csv")}
    antigos = ler_csv(DADOS / "casos-30-d2.csv")
    ids_antigos = {int(linha["udi"]) for linha in antigos}
    if len(fonte) != len(todos) or len(explorados) != 200:
        raise ValueError("A procedência das bases deve ser verificada.")
    if len(antigos) != 30 or len(ids_antigos) != 30 or not ids_antigos <= explorados:
        raise ValueError("Os 30 casos originais devem estar na amostra da D1.")
    campos_texto = {"maquina", "tipo"}
    for caso in antigos:
        original = fonte[int(caso["udi"])]
        for campo in CHAVES_FONTE:
            coincide = (caso[campo] == original[campo] if campo in campos_texto
                        else float(caso[campo]) == float(original[campo]))
            if not coincide:
                raise ValueError(f"UDI {caso['udi']}: divergência em {campo}.")

    rng = np.random.default_rng(SEMENTE)
    novos = []
    for rotulo, n in (("1", 8), ("0", 22)):
        elegiveis = sorted(udi for udi, linha in fonte.items()
                           if udi not in explorados and linha["falha"] == rotulo)
        for udi in sorted(rng.choice(elegiveis, size=n, replace=False)):
            novos.append({
                **fonte[int(udi)], "categoria": "ampliacao",
                "motivo_selecao": "sorteio estratificado sem reposicao fora da amostra D1",
                "origem": "AI4I_ampliacao_D3",
            })
    casos = [{**caso, "origem": "AI4I_casos_30_D2"} for caso in antigos] + novos
    reservados = explorados | {int(caso["udi"]) for caso in novos}
    treino = [linha for udi, linha in fonte.items() if udi not in reservados]
    return casos, treino


def percepcao(caso):
    """Únicos campos encaminhados a cada variante durante a avaliação."""
    return {campo: caso[campo] for campo in CAMPOS}


def caracteristicas(entrada):
    """Sensores da D2 e duas grandezas derivadas das mesmas leituras."""
    rota = float(entrada["rotacao"])
    torque = float(entrada["torque"])
    ar = float(entrada["temperatura_ar"])
    processo = float(entrada["temperatura_processo"])
    return [
        ar, processo, rota, torque, float(entrada["desgaste"]),
        processo - ar, torque * (2 * math.pi / 60) * rota,
        *(int(entrada["tipo"] == tipo) for tipo in ("L", "M", "H")),
    ]


NOMES_CARACTERISTICAS = [
    "temperatura_ar_K", "temperatura_processo_K", "rotacao_rpm", "torque_Nm",
    "desgaste_min", "delta_temperatura_K", "potencia_W", "tipo_L", "tipo_M", "tipo_H",
]


def treinar_variante_b(treino):
    modelo = DecisionTreeClassifier(
        max_depth=3, min_samples_leaf=30, class_weight="balanced", random_state=SEMENTE
    )
    modelo.fit(
        [caracteristicas(percepcao(caso)) for caso in treino],
        [int(caso["falha"]) for caso in treino],
    )
    return modelo


def decidir_b(entrada, estado, modelo):
    """Mantém validação e abstenções da D2. Troca a regra de alerta."""
    parecer = decidir(entrada, estado)
    if parecer["alerta"] is None:
        return parecer
    alerta = int(modelo.predict([caracteristicas(estado.fatos)])[0])
    nivel = "alto" if alerta else "medio" if float(estado.fatos["desgaste"]) > 200 else "baixo"
    return {
        **parecer, "alerta": alerta, "nivel_risco": nivel,
        "justificativa": "Árvore multivariada. Parecer didático para revisão técnica.",
    }


def avaliar(casos, modelo):
    resultados = []
    for caso in casos:
        entrada = percepcao(caso)
        esperado = int(caso["falha"])
        a = decidir(entrada, Estado())["alerta"]
        b = decidir_b(entrada, Estado(), modelo)["alerta"]
        resultados.append({
            "udi": int(caso["udi"]), "falha": esperado,
            "previsao_a": a, "previsao_b": b,
            "variante_a": int(a == esperado), "variante_b": int(b == esperado),
        })
    return resultados


def medir_latencia(casos, modelo, rodadas=50):
    """Mede decisão local com estado novo, excluindo ajuste e leitura dos CSVs."""
    entradas = [percepcao(caso) for caso in casos]
    funcoes = {"A": lambda entrada: decidir(entrada, Estado()),
               "B": lambda entrada: decidir_b(entrada, Estado(), modelo)}
    tempos = {"A": [], "B": []}
    for entrada in entradas:
        for funcao in funcoes.values():
            funcao(entrada)
    for rodada in range(rodadas):
        ordem = ("A", "B") if rodada % 2 == 0 else ("B", "A")
        for entrada in entradas:
            for versao in ordem:
                inicio = perf_counter_ns()
                funcoes[versao](entrada)
                tempos[versao].append((perf_counter_ns() - inicio) / 1000)
    return tempos


def escrever_csv(caminho, linhas, colunas):
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas, extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(linhas)


def gerar():
    casos, treino = preparar_casos()
    modelo = treinar_variante_b(treino)
    resultado = avaliar(casos, modelo)
    escrever_csv(RAIZ / "casos-60.csv", casos, COLUNAS)
    escrever_csv(RAIZ / "acertos.csv", resultado, ("variante_a", "variante_b"))
    return casos, treino, modelo, resultado


if __name__ == "__main__":
    casos, treino, _, resultados = gerar()
    print(f"{len(casos)} casos avaliados, {len(treino)} reservados para treino.")
    for variante in ("variante_a", "variante_b"):
        print(f"{variante}: {sum(linha[variante] for linha in resultados)}/{len(casos)} acertos")
