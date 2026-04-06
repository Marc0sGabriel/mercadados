from dataclasses import dataclass

@dataclass
class ItemVenda:
  venda_id: int
  produto_id: int
  quantidade: int
  valor_unitario: int