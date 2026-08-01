# === Heranca e polimorfismo ===

# Animal e a classe base com comportamento comum.
class Animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        # Metodo generico que sera especializado nas subclasses.
        raise NotImplementedError("Subclasses devem implementar emitir_som.")


# Cachorro herda de Animal e redefine o comportamento.
class Cachorro(Animal):
    def emitir_som(self):
        print(f"{self.nome} faz: Au au!")


# Gato tambem herda de Animal, mas tem outra implementacao.
class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} faz: Miau!")


# Polimorfismo: objetos diferentes respondem ao mesmo metodo.
animais = [Cachorro("Rex"), Gato("Mia")]

for animal in animais:
    animal.emitir_som()
