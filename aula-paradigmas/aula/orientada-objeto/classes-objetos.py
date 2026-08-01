# === Classes e objetos ===

# Classe e o molde que define atributos e comportamentos.
class Carro:
    def __init__(self, marca, modelo, ano):
        # Atributos guardam o estado de cada objeto.
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    # Metodos definem comportamentos do objeto.
    def exibir_detalhes(self):
        print(f"Carro: {self.marca} {self.modelo}, Ano: {self.ano}")


# Objeto e uma instancia concreta da classe.
meu_carro = Carro("Toyota", "Corolla", 2020)

# A chamada usa os dados armazenados no proprio objeto.
meu_carro.exibir_detalhes()

# Outro objeto pode usar a mesma classe com valores diferentes.
outro_carro = Carro("Honda", "Civic", 2022)
outro_carro.exibir_detalhes()
