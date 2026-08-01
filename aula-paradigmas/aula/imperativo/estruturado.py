# === Paradigma estruturado ===

# O codigo e dividido em funcoes pequenas, decisoes e repeticoes claras.
def encontrar_maior_menor(numeros):
    if not numeros:
        return None, None

    maior = numeros[0]
    menor = numeros[0]

    # Percorre a lista atualizando o maior e o menor valor encontrados.
    for numero in numeros:
        if numero > maior:
            maior = numero
        elif numero < menor:
            menor = numero

    return maior, menor


numeros = [3, 1, 7, 4, 2]
maior, menor = encontrar_maior_menor(numeros)
print(f"Maior: {maior}, Menor: {menor}")


def calcular_media(notas):
    soma = 0

    # Soma as notas de forma explicita.
    for nota in notas:
        soma += nota

    return soma / len(notas)


def classificar_aluno(notas):
    media = calcular_media(notas)

    # A estrutura condicional organiza as regras de classificacao.
    if media >= 7:
        return "Aprovado"
    if media >= 5:
        return "Recuperacao"
    return "Reprovado"


notas_aluno = [7, 6, 5, 8, 9]
print(f"Resultado: {classificar_aluno(notas_aluno)}")
