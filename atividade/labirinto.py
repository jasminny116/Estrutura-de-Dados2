import random
from pilha import Pilha

def criar_labirinto(n=15):
    lab = [["LIVRE" for _ in range(n + 1)] for _ in range(n + 1)]

    # Bordas com parede
    for i in range(1, n + 1):
        lab[1][i] = "PAREDE"
        lab[n][i] = "PAREDE"
        lab[i][1] = "PAREDE"
        lab[i][n] = "PAREDE"

    # Interior: cerca de 1/3 de parede
    for i in range(2, n):
        for j in range(2, n):
            if random.randrange(3) == 0:
                lab[i][j] = "PAREDE"

    # Entrada e saída livres
    lab[2][2] = "LIVRE"
    lab[n - 1][n] = "LIVRE"
    return lab

def resolver_labirinto(lab):
    n = len(lab) - 1
    i, j = 2, 2
    saida_i, saida_j = n - 1, n
    pilha = Pilha()

    while not (i == saida_i and j == saida_j):
        lab[i][j] = "VISITADA"

        if lab[i][j + 1] == "LIVRE":
            pilha.empilhar((i, j))
            j += 1
        elif lab[i + 1][j] == "LIVRE":
            pilha.empilhar((i, j))
            i += 1
        elif lab[i][j - 1] == "LIVRE":
            pilha.empilhar((i, j))
            j -= 1
        elif lab[i - 1][j] == "LIVRE":
            pilha.empilhar((i, j))
            i -= 1
        else:
            lab[i][j] = "BECO"
            if pilha.vazia():
                return False
            i, j = pilha.desempilhar()

    lab[saida_i][saida_j] = "VISITADA"
    return True

if __name__ == "__main__":
    matriz = criar_labirinto(15)
    print("Saída encontrada!" if resolver_labirinto(matriz) else "Não há saída!")
