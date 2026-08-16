
import pytest
from unittest.mock import Mock
from app.domain.pedido.pedido_entity import Pedido, StatusPedido
from datetime import datetime
from uuid import uuid4


class TestePedido:

    # teste de inicialização
    def test_inicializacao_pedido(self):

        pedido_id = uuid4()
        cliente_id = uuid4()

        pedido = Pedido(
            id=pedido_id,
            cliente_id=cliente_id,
        )

        #verificar os atributos
        assert pedido.id == pedido_id
        assert pedido.cliente_id == cliente_id
        assert pedido.itens == []
        assert pedido.status == StatusPedido.PENDENTE
        assert isinstance(pedido.criado_em, datetime)

    # teste de validação

    # tested e validação id do pedido
    def test_validacao_id_pedido(self):
        with pytest.raises(ValueError, match="O id do pedido deve ser um UUID."):
            pedido = Pedido(
                id=1,
                cliente_id=uuid4()
            )

    # teste de validação id do cliente
    def test_validacao_id_cliente(self):
        with pytest.raises(ValueError, match="O id do cliente deve ser um UUID."):
            pedido = Pedido(
                id=uuid4(),
                cliente_id=1
            )

    # teste de métodos
    
    # teste da adição de itens no pedido
    def test_adiconar_item(self):

        pedido = Pedido(
            id=uuid4(),
            cliente_id=uuid4()
        )

        item = Mock()
        item.produto_id = uuid4()
        item.quantidade = 2

        pedido.adicionar_item(item)

        assert len(pedido.itens) == 1
        assert pedido.itens[0] == item

    def test_adicionar_itens_diferentes(self):
        pedido = Pedido(
                    id=uuid4(),
                    cliente_id=uuid4()
                )
        # Item 1 
        item_1 = Mock()
        item_1.produto_id = uuid4()
        item_1.quantidade = 2

        # Item 2 
        item_2 = Mock()
        item_2.produto_id = uuid4()
        item_2.quantidade = 3

        pedido.adicionar_item(item_1)
        pedido.adicionar_item(item_2)

        assert pedido.itens[0] == item_1
        assert pedido.itens[1] == item_2
        assert len(pedido.itens) == 2

    def test_adicionar_item_pedido_nao_pendente(self):

        pedido = Pedido(
            id=uuid4(),
            cliente_id=uuid4(),
            status=StatusPedido.PAGO
            )
        
        item_1 = Mock()
        item_1.produto_id = uuid4()
        item_1.quantidade = 2

        with pytest.raises(ValueError, match="Não é possível adicionar itens a um pedido que não está pendente!"):
            pedido.adicionar_item(item_1)

    def test_remover_item(self):
        pass

    def test_remover_item_nao_pendente(self):
        pass

    def test_calcular_total(self):
        pass

    def test_pagar_pedido(self):
        pass

    def test_pagar_pedido_valor_superior(self):
        pass

    def test_pagar_pedido_valor_insuficiente(self):
        pass