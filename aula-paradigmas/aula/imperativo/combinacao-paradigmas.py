# === Combinacao de paradigmas ===

# Esta funcao tem estilo funcional: recebe entradas e retorna uma saida.
def aplicar_desconto(preco, desconto):
    return preco * (1 - desconto)


# Esta funcao usa estilo imperativo: controla uma variavel acumuladora.
def calcular_total_com_desconto(precos, desconto):
    total = 0

    # O loop explicita passo a passo como o total sera calculado.
    for preco in precos:
        total += aplicar_desconto(preco, desconto)

    return total


precos = [100, 200, 300, 400, 500]
desconto = 0.10

total = calcular_total_com_desconto(precos, desconto)
print(f"Total com desconto: R$ {total:.2f}")


# O mesmo dominio pode combinar decomposicao em funcoes e controle imperativo.
def calcular_preco_medio(precos, desconto):
    total = calcular_total_com_desconto(precos, desconto)
    return total / len(precos)


preco_medio = calcular_preco_medio(precos, desconto)
print(f"Preco medio com desconto: R$ {preco_medio:.2f}")
