import pytest
from uuid import uuid4
from app.domain.cliente.email_vo import Email
from app.domain.cliente.cliente_entity import Cliente

class TestCliente:

    # Testar a inicialização do cliente
    def test_inicializacao_cliente(self):
        client_id = uuid4()
        nome = "Alex"
        email = Email("alex.csousa@teste.com.br")

        cliente  = Cliente(
            id=client_id,
            nome=nome,
            email=email,
            ativo=True
        )

        # Oque eu espero que o teste valide
        assert cliente.id == client_id
        assert cliente.nome == nome
        assert cliente.email == email
        assert cliente.ativo is True

    # --- Validações dos atributos de cliente ---

    # testar a validação do id do cliente 
    def test_validacao_id_cliente(self):
        with pytest.raises(
            ValueError, match="O id deve ser UUID."
        ):
            cliente = Cliente(
                id=1,
                nome="Alex",
                email=Email("alex.csousa@teste.com")
            )

        
    # testar a validação do nome do cliente 
    def teste_validacao_nome_cliente(self):
        with pytest.raises(ValueError, match="O nome do cliente é obrigatório."):
            cliente = Cliente(
                id=uuid4(),
                nome="",
                email=Email("alex.csousa@teste.com.br")
            )

    # testar a ativação e desativação do cliente
    def test_desativar_cliente(self):
        cliente = Cliente(
            id=uuid4(),
            nome="Alex Sousa",
            email = Email("alex.csousa@teste.com.br")
        )

        cliente.desativar() # -> ativo vai se tornar False

        assert cliente.ativo is False

    # testar a ativação e desativação do cliente
    def test_ativar_cliente(self):
        cliente = Cliente(
            id=uuid4(),
            nome="Alex Sousa",
            email = Email("alex.csousa@teste.com.br")
        )

        cliente.desativar() # -> ativo vai se tornar False
        cliente.ativar() # -> ativo vai se tornar True

        assert cliente.ativo is True