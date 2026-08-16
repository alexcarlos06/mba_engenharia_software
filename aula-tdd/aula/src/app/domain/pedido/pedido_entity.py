from enum import Enum
from dataclasses import dataclass, field
from typing import List
from uuid import uuid4, UUID
from datetime import datetime
from app.domain.pedido.item_pedido_entity import ItemPedido


class StatusPedido(Enum):
    PENDENTE =  "PENDENTE"
    PAGO = "PAGO"
    CANCELADO = "CANCELADO"

class Pedido:

    def __init__(self, 
        id: UUID,
        cliente_id: UUID,
        itens: List | None = None,
        status: StatusPedido = StatusPedido.PENDENTE,
        criado_em: datetime=datetime.now()):

        self.id = id
        self.cliente_id = cliente_id
        self.itens = itens if itens is not None else []
        self.status = status
        self.criado_em = criado_em

        self.validar()

    def validar(self):
        if not isinstance (self.id, UUID):
            raise ValueError("O id do pedido deve ser um UUID.")
        
        if not isinstance (self.cliente_id, UUID):
            raise ValueError("O id do cliente deve ser um UUID.")


    def adicionar_item(self, novo_item: ItemPedido):

        if self.status != StatusPedido.PENDENTE:
            raise ValueError("Não é possível adicionar itens a um pedido que não está pendente!")

        self.itens.append(novo_item)