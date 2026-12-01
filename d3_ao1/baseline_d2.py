"""Linha de base didática do AMS; nenhuma saída autoriza intervenção.

Execute a avaliação pelo avaliar_baseline.py. A regra desgaste > 245 min é
a referência explorada na D1; não foi ajustada sobre os 30 casos desta entrega.
Rótulos de falha nunca entram no cálculo da decisão.
"""
from dataclasses import dataclass, field
import math


CAMPOS = ('tipo', 'temperatura_ar', 'temperatura_processo', 'rotacao', 'torque', 'desgaste')


@dataclass
class Estado:
    """Fatos acumulados POR OS; uma OS nova recebe um Estado novo.

    Guarda dados observados e lacunas, não inventa histórico físico ou temporal.
    Uma segunda percepção da mesma OS pode completar a primeira.
    """
    fatos: dict = field(default_factory=dict)
    rodadas: int = 0


def decidir(registro: dict, estado: Estado) -> dict:
    estado.rodadas += 1
    # Lista permitida impede usar, inclusive por engano, o desfecho da própria previsão.
    for campo in CAMPOS:
        if campo in registro:
            estado.fatos[campo] = registro[campo]
    faltantes = [c for c in CAMPOS if c not in estado.fatos or estado.fatos[c] is None]
    if faltantes:
        return dict(nivel_risco=None, alerta=None, acao='solicitar_complementacao',
                    justificativa='Faltam: ' + ', '.join(faltantes))
    f = estado.fatos
    try:
        valores = {c: float(f[c]) for c in CAMPOS if c != 'tipo'}
    except (TypeError, ValueError, OverflowError):
        return dict(nivel_risco=None, alerta=None, acao='escalar_revisao_humana',
                    justificativa='Leitura não numérica; nenhuma previsão emitida.')
    if (f['tipo'] not in {'L', 'M', 'H'}
            or any(not math.isfinite(v) for v in valores.values())
            or not 0 <= valores['desgaste'] <= 400
            or not 500 <= valores['rotacao'] <= 5000
            or not 0 <= valores['torque'] <= 200
            or not 250 <= valores['temperatura_ar'] <= 330
            or not 250 <= valores['temperatura_processo'] <= 340
            or valores['temperatura_processo'] <= valores['temperatura_ar']):
        return dict(nivel_risco=None, alerta=None, acao='escalar_revisao_humana',
                    justificativa='Leitura fora do contrato físico da D1.')
    if valores['desgaste'] > 245:
        nivel, alerta = 'alto', 1
    elif valores['desgaste'] > 200:
        nivel, alerta = 'medio', 0
    else:
        nivel, alerta = 'baixo', 0
    return dict(nivel_risco=nivel, alerta=alerta, acao='comunicar_parecer_ao_tecnico',
                justificativa='Regra de desgaste; rótulo binário não valida três classes. '
                              'Parecer demonstrativo, sem autorização de execução.')


if __name__ == '__main__':
    import sys
    from pathlib import Path
    raiz = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(raiz))
    from avaliar_baseline import avaliar
    import json
    print(json.dumps(avaliar(raiz / 'casos-30.csv')['resumo'], ensure_ascii=False, indent=2))
