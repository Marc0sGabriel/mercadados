from dataclasses import dataclass

@dataclass
class Venda:
  id: int
  data_da_venda: str
  valor_total: int
  quantidade_produtos: int