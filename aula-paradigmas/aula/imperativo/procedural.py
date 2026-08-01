# === Paradigma procedural ===

# O programa e organizado em procedimentos/funcoes que executam tarefas.
def somar_lista(numeros):
    soma = 0

    # A sequencia de comandos deixa claro como chegar ao resultado.
    for numero in numeros:
        soma += numero

    return soma


numeros = [1, 2, 3, 4, 5]
print(somar_lista(numeros))  # Resultado: 15


def gerar_pares(inicio, fim):
    pares = []

    # O intervalo inclui o valor final por isso usamos fim + 1.
    for numero in range(inicio, fim + 1):
        if numero % 2 == 0:
            pares.append(numero)

    return pares


print(gerar_pares(1, 10))  # Resultado: [2, 4, 6, 8, 10]


def calcular_fatorial(numero):
    if numero < 0:
        return None

    fatorial = 1
    for valor in range(1, numero + 1):
        fatorial *= valor

    return fatorial


print(f"Fatorial de 5: {calcular_fatorial(5)}")
