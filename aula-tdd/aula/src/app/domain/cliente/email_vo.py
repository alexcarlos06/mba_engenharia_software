

class Email:

    valor: str

    def __init__(self, valor:str) :
        self.valor = valor

email = Email(valor="alex.csousa@teste.com.br")
print(email.valor)