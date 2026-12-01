import random
from fila import Fila

def transacao():
    escolha = random.randrange(3)
    if escolha == 0:
        return 60
    if escolha == 1:
        return 90
    return 120

def simular(fim=14400, chance_chegada=30):
    fila = Fila()
    guiches = [0, 0, 0]
    cronometro = 0
    atendidos = 0
    soma_espera = 0.0

    while cronometro < fim or not fila.vazia():
        if cronometro < fim and random.randrange(chance_chegada) == 0:
            fila.enfileirar(cronometro)

        for g in range(3):
            if guiches[g] == 0 and not fila.vazia():
                chegada = fila.desenfileirar()
                soma_espera += (cronometro - chegada) / 60
                guiches[g] = transacao()
                atendidos += 1

        for g in range(3):
            if guiches[g] > 0:
                guiches[g] -= 1

        cronometro += 1

    media_espera = soma_espera / atendidos if atendidos > 0 else 0.0
    tempo_extra = max(0.0, (cronometro - fim) / 60)

    return {
        "atendidos": atendidos,
        "media_espera": round(media_espera, 1),
        "tempo_extra": round(tempo_extra, 1),
    }


if __name__ == "__main__":
    r = simular()
    print("Total de clientes atendidos:", r["atendidos"])
    print("Tempo médio de espera na fila:", r["media_espera"], "min")
    print("Tempo extra de expediente:", r["tempo_extra"], "min")
