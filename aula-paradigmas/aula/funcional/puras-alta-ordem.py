# === Funcoes puras e funcoes de alta ordem ===

# Uma funcao pura depende apenas dos parametros e nao altera estado externo.
def somar(a, b):
    return a + b


print(somar(3, 4))  # Sempre retorna 7 para as mesmas entradas.


# Funcao de alta ordem: recebe outra funcao como argumento.
def aplicar_duas_vezes(funcao, valor):
    primeiro_resultado = funcao(valor)
    return funcao(primeiro_resultado)


# Esta funcao tambem e pura, pois nao modifica variaveis fora dela.
def incrementar(numero):
    return numero + 1


print(aplicar_duas_vezes(incrementar, 5))  # Resultado: 7


# Outra funcao de alta ordem: aplica uma transformacao a cada item.
def transformar_lista(funcao, valores):
    return [funcao(valor) for valor in valores]


def elevar_ao_quadrado(numero):
    return numero**2


numeros = [1, 2, 3, 4, 5]
quadrados = transformar_lista(elevar_ao_quadrado, numeros)
print(quadrados)  # Resultado: [1, 4, 9, 16, 25]
