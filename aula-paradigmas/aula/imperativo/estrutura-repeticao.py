# === Estruturas de repeticao ===

# while repete enquanto uma condicao for verdadeira.
limite = 100
soma = 0
numero = 1

while soma < limite:
    soma += numero
    numero += 1

print(f"Soma: {soma}; ultimo numero usado: {numero - 1}")

# for percorre uma sequencia conhecida de valores.
for numero in range(1, 100):
    if numero % 7 == 0:
        print(f"Primeiro numero divisivel por 7: {numero}")
        break  # Encerra o loop assim que encontra o primeiro resultado.

# Um loop tambem pode validar colecoes item por item.
numeros = [1, 2, 3, 4, 5]
todos_positivos = True

for numero in numeros:
    if numero <= 0:
        todos_positivos = False
        break

print("Todos os numeros sao positivos?", todos_positivos)
