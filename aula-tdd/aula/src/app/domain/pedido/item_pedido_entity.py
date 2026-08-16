from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass
class ItemPedido:
    id: UUID
    produto_id: UUID
    preco_unitario: float
    quantidade: int 

    def __post_init__(self):
         self.validar()

    def validar(self):
        if not isinstance(self.id, UUID):
            raise ValueError("O id deve ser um UUID.")
        
        if not isinstance(self.produto_id, UUID):
                raise ValueError("O id do produto deve ser um UUID.")

        if self.quantidade <= 0:
             raise ValueError("A quantidade do item deve ser maior que zero.")

        if not isinstance(self.quantidade, int):
             raise ValueError("A quantidade deve ser do tipo inteiro.")

        if not isinstance(self.preco_unitario, float):
             raise ValueError("O preço unitário deve ser do tipo float.")

        if self.preco_unitario <=0:
             raise ValueError("O preço unitário deve ser maior do que zero.")