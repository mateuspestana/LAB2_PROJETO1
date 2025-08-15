def cumprimento(nome):
    return f"Olá, {nome}!"

cumprimento("Matheus Cavalcanti Pestana")

import random

numeros = [random.randint(1, 100) for _ in range(7)]

media_numeros = sum(numeros) / len(numeros)
print(media_numeros)