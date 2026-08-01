# === Map, filter e reduce ===

from functools import reduce

# Lista base usada nos exemplos.
valores = [1, 2, 3, 4]

# map transforma cada elemento, sem alterar a lista original.
valores_dobrados = list(map(lambda numero: numero * 2, valores))
print(valores_dobrados)  # Resultado: [2, 4, 6, 8]

# filter seleciona apenas os elementos que satisfazem uma regra.
valores_pares = list(filter(lambda numero: numero % 2 == 0, valores))
print(valores_pares)  # Resultado: [2, 4]

# reduce combina todos os elementos em um unico resultado acumulado.
soma_total = reduce(lambda acumulado, numero: acumulado + numero, valores)
print(soma_total)  # Resultado: 10

# Exemplo combinado: filtrar pares, dobrar cada par e somar o resultado.
numeros = [1, 2, 3, 4, 5, 6]
pares = filter(lambda numero: numero % 2 == 0, numeros)
dobrados = map(lambda numero: numero * 2, pares)
total = reduce(lambda acumulado, numero: acumulado + numero, dobrados)
print(total)  # Resultado: 24
