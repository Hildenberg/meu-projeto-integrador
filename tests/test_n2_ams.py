"""Confere a integração entre a AO1 congelada e a comparação da N2."""
from pathlib import Path

import pytest

from ao1 import avaliar, ler_csv, preparar_casos, treinar_variante_b
from d3_ao1.comum.comparar import comparar


RAIZ = Path(__file__).resolve().parents[1]


def test_acertos_publicados_reproduzem_os_pares_da_ao1():
    casos, treino = preparar_casos()
    assert [int(caso["udi"]) for caso in casos] == [
        int(caso["udi"]) for caso in ler_csv(RAIZ / "casos-60.csv")
    ]
    assert {int(caso["udi"]) for caso in casos}.isdisjoint(
        int(caso["udi"]) for caso in treino
    )
    resultados = avaliar(casos, treinar_variante_b(treino))
    publicado = ler_csv(RAIZ / "acertos.csv")
    assert len(resultados) == len(publicado) == 60
    for variante in ("variante_a", "variante_b"):
        assert [caso[variante] for caso in resultados] == [
            int(caso[variante]) for caso in publicado
        ]


def test_comparacao_n2_usa_mcnemar_exato_para_20_discordancias():
    pares = ler_csv(RAIZ / "acertos.csv")
    resultado = comparar([int(p["variante_a"]) for p in pares],
                        [int(p["variante_b"]) for p in pares])
    assert resultado.teste == "binomial_exato"
    assert (resultado.tabela.so_a, resultado.tabela.so_b) == (5, 15)
    assert resultado.diferenca == pytest.approx(10 / 60)
    assert resultado.p_valor == pytest.approx(0.04138946533203125)
