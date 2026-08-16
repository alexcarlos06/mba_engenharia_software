

from app.domain.pedido.item_pedido_entity import ItemPedido
from uuid import uuid4

import pytest


class TesteItemPedido:

    # teste da inicialização de um item de um pedido
    def test_inicializacao_item_pedido(self):
        item_id = uuid4()
        produto_id = uuid4()
        preco_unitario = 100.00
        quantidade = 2

        item = ItemPedido(
            id = item_id,
            produto_id = produto_id,
            preco_unitario = preco_unitario,
            quantidade = quantidade
        )

        assert item.id == item_id
        assert item.produto_id == produto_id
        assert item.preco_unitario == preco_unitario
        assert item.quantidade == quantidade

    # teste das validações

    # valida id do item do pedido
    def test_validacao_id_item_pedido(self):
        with pytest.raises(ValueError, match="O id deve ser um UUID"):
            ItemPedido(
                id=1,
                produto_id = uuid4(),
                preco_unitario = 100.00,
                quantidade = 2
            )

    # valida id do produto
    def test_validacao_id_produto(self):
        with pytest.raises(ValueError, match="O id do produto deve ser um UUID."):
            ItemPedido(
                id=uuid4(),
                produto_id = 1,
                preco_unitario = 100.00,
                quantidade = 2
            )

    # valida se o preço unitário é do tipo float
    def test_validacao_tipo_preco_unitario(self):
        with pytest.raises(ValueError, match="O preço unitário deve ser do tipo float."):
            ItemPedido(
                id=uuid4(),
                produto_id = uuid4(),
                preco_unitario = 0,
                quantidade = 2
            )

    # valida se o preço unitário é do tipo float
    def test_validacao_preco_unitario(self):
        with pytest.raises(ValueError, match="O preço unitário deve ser maior do que zero."):
            ItemPedido(
                id=uuid4(),
                produto_id = uuid4(),
                preco_unitario = -1.2,
                quantidade = 2
            )

    # valida se a quantidade do item é maior que zero
    def test_quantidade_zerada_ou_negativa(self):
        with pytest.raises(ValueError, match="A quantidade do item deve ser maior que zero."):
                    ItemPedido(
                        id=uuid4(),
                        produto_id = uuid4(),
                        preco_unitario = 0,
                        quantidade = 0
                    )

    # valida se a quantidade é um número inteiro
    def test_validacao_quantidade(self):
        with pytest.raises(ValueError, match="A quantidade deve ser do tipo inteiro."):
            ItemPedido(
                id=uuid4(),
                produto_id = uuid4(),
                preco_unitario = 100.00,
                quantidade = 2.1
            )


    # teste dos métodos
