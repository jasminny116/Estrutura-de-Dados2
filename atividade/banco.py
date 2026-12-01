
import random
from fila import Fila


def chegada_cliente(fila, tempo):
    """Verifica se um cliente chegou."""
    if tempo < 14400 and random.randint(1, 30) == 1:
        fila.enfileirar(tempo)


def atender_clientes(fila, guiches, tempo):
    """Atende clientes nos guichês disponíveis."""
    atendidos = 0
    espera_total = 0

    for i in range(3):

        if guiches[i] == 0 and not fila.vazia():

            chegada = fila.desenfileirar()

            espera_total += tempo - chegada
            atendidos += 1

            guiches[i] = random.choice([60, 90, 120])

    return atendidos, espera_total


def atualizar_guiches(guiches):
    """Diminui o tempo de atendimento dos guichês."""
    for i in range(3):

        if guiches[i] > 0:
            guiches[i] -= 1


def simular_atendimento():

    fila = Fila()
    guiches = [0, 0, 0]

    tempo = 0
    atendidos = 0
    espera_total = 0

    while tempo < 14400 or not fila.vazia() or any(guiches):

        chegada_cliente(fila, tempo)

        quantidade, espera = atender_clientes(fila, guiches, tempo)

        atendidos += quantidade
        espera_total += espera

        atualizar_guiches(guiches)

        tempo += 1

    if atendidos > 0:
        media = espera_total / atendidos
    else:
        media = 0

    return atendidos, media
