# === Imutabilidade ===

# Tuplas sao imutaveis: depois de criadas, seus itens nao podem ser alterados.
tupla_original = (1, 2, 3)

# A linha abaixo causaria TypeError, pois tenta modificar a tupla existente.
# tupla_original[0] = 99

# No paradigma funcional, preferimos criar um novo valor em vez de alterar o atual.
nova_tupla = tupla_original + (4,)

# A tupla original continua igual, o que reduz efeitos colaterais no programa.
print(f"Tupla original: {tupla_original}")
print(f"Nova tupla: {nova_tupla}")

# Listas sao mutaveis; este contraste ajuda a visualizar a diferenca.
lista = [1, 2, 3]
lista.append(4)  # Modifica a propria lista.
print(f"Lista modificada: {lista}")
