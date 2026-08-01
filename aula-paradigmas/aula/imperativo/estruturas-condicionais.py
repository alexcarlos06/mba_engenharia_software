# === Estruturas condicionais ===

# if/else permite executar caminhos diferentes conforme uma condicao.
numero = 7

if numero % 2 == 0:
    print(f"{numero} e par.")
else:
    print(f"{numero} e impar.")

# Condicionais tambem podem ser usadas dentro de repeticoes.
numeros = [5, -3, 7, -1, 0, -6]

for indice in range(len(numeros)):
    if numeros[indice] < 0:
        numeros[indice] = 0

print(numeros)  # Resultado: [5, 0, 7, 0, 0, 0]

# elif permite criar mais de duas faixas de decisao.
idade = 16

if idade < 16:
    print("A pessoa ainda nao pode votar.")
elif idade < 18:
    print("A pessoa pode votar de forma facultativa.")
else:
    print("A pessoa deve votar.")
