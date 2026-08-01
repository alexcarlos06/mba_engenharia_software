# === Recursao ===

# Recursao acontece quando uma funcao chama a si mesma.
def fatorial(numero):
    # Caso base: ponto de parada da recursao.
    if numero == 0:
        return 1

    # Caso recursivo: reduz o problema ate chegar ao caso base.
    return numero * fatorial(numero - 1)


print(fatorial(5))  # Resultado: 120


# Fibonacci recursivo mostra que cada termo depende dos dois anteriores.
def fibonacci(posicao):
    # Casos base da sequencia.
    if posicao == 0:
        return 0
    if posicao == 1:
        return 1

    # Soma das duas chamadas recursivas anteriores.
    return fibonacci(posicao - 1) + fibonacci(posicao - 2)


print(fibonacci(6))  # Resultado: 8
