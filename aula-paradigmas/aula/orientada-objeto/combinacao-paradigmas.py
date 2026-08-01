# === POO combinada com estilo imperativo ===

from typing import List


# A classe Funcionario agrupa dados e comportamentos relacionados.
class Funcionario:
    def __init__(self, nome: str, salario: float):
        self.nome = nome
        self.__salario = salario  # Atributo privado para proteger o saldo salarial.

    def get_salario(self):
        return self.__salario

    def aumentar_salario(self, percentual: float):
        # A regra de negocio fica dentro do objeto.
        if percentual <= 0:
            print("O percentual deve ser positivo.")
            return

        aumento = self.__salario * (percentual / 100)
        self.__salario += aumento


# A funcao abaixo usa loop imperativo sobre uma lista de objetos.
def calcular_media_salarial(funcionarios: List[Funcionario]):
    total_salarios = 0

    for funcionario in funcionarios:
        total_salarios += funcionario.get_salario()

    return total_salarios / len(funcionarios) if funcionarios else 0


funcionarios = [
    Funcionario("Alice", 3000),
    Funcionario("Bob", 4000),
    Funcionario("Charlie", 5000),
]

for funcionario in funcionarios:
    print(f"Salario inicial de {funcionario.nome}: R$ {funcionario.get_salario():.2f}")

funcionarios[1].aumentar_salario(10)

print("\nApos aumento:")
for funcionario in funcionarios:
    print(f"Salario de {funcionario.nome}: R$ {funcionario.get_salario():.2f}")

media = calcular_media_salarial(funcionarios)
print(f"\nMedia salarial: R$ {media:.2f}")
