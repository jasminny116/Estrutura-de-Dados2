import random
from labirinto import criar_labirinto, resolver_labirinto


def test_labirinto_tem_saida():
    random.seed(1)
    lab = criar_labirinto(5)
    for i in range(2, 5):
        for j in range(2, 6):
            lab[i][j] = "LIVRE"

    assert resolver_labirinto(lab) is True
    assert lab[4][5] == "VISITADA"


def test_labirinto_sem_saida():
    random.seed(1)
    lab = criar_labirinto(5)
    for i in range(2, 5):
        for j in range(2, 6):
            lab[i][j] = "LIVRE"
    for i in range(2, 5):
        lab[i][5] = "PAREDE"

    assert resolver_labirinto(lab) is False
