import random
from banco import simular, transacao


def test_transacao_valida():
    random.seed(1)
    tempos = {transacao() for _ in range(20)}
    assert tempos.issubset({60, 90, 120})


def test_simulacao_com_chegadas():
    random.seed(1)
    resultado = simular(fim=120, chance_chegada=1)
    assert resultado["atendidos"] > 0
    assert resultado["tempo_extra"] > 0
