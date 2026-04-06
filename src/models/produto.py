from dataclasses import dataclass

@dataclass
class Produto:
  id: int
  nome: str
  preco: int
  custo: int
  estoque_atual: int