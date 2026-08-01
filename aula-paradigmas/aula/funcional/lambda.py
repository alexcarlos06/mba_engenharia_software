# === Funcoes anonimas: lambda ===

# lambda cria uma funcao pequena sem precisar usar def.
dobro = lambda numero: numero * 2

# A variavel dobro passa a apontar para essa funcao anonima.
print(dobro(4))  # Resultado: 8

# lambdas sao comuns em funcoes de alta ordem como map e filter.
valores = [1, 2, 3, 4]

# map aplica a funcao a cada item da lista.
valores_dobrados = list(map(lambda numero: numero * 2, valores))
print(valores_dobrados)  # Resultado: [2, 4, 6, 8]

# filter mantem apenas os itens que atendem a condicao.
numeros_impares = list(filter(lambda numero: numero % 2 != 0, range(1, 11)))
print(numeros_impares)  # Resultado: [1, 3, 5, 7, 9]
