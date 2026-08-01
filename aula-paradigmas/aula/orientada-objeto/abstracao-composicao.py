# === Abstracao e composicao ===

from abc import ABC, abstractmethod


# Uma classe abstrata define um contrato para outras classes.
class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self):
        # Subclasses devem implementar este metodo.
        raise NotImplementedError


# Circulo implementa o contrato de FormaGeometrica.
class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return 3.14 * self.raio**2


# Retangulo tambem implementa o mesmo contrato, mas com outra formula.
class Retangulo(FormaGeometrica):
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def calcular_area(self):
        return self.largura * self.altura


formas = [Circulo(5), Retangulo(3, 4)]

for forma in formas:
    print(f"Area: {forma.calcular_area()}")


# Composicao representa a relacao "tem um".
class Motor:
    def __init__(self, potencia):
        self.potencia = potencia


class Carro:
    def __init__(self, marca, modelo, motor):
        self.marca = marca
        self.modelo = modelo
        self.motor = motor  # O carro tem um motor.

    def exibir_detalhes(self):
        print(f"Carro: {self.marca} {self.modelo}, Motor: {self.motor.potencia} CV")


motor = Motor(150)
carro = Carro("Honda", "Civic", motor)
carro.exibir_detalhes()
