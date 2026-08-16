from app.domain.cliente.email_vo import Email

class TestEmail:

    # Testar a inicialização do email
    def test_inicialização_email(self):

        email = Email("alex.csousa@teste.com")

        assert email.valor == "alex.csousa@teste.com"