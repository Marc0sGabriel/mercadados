from services.services import editar_produto_por_id, registrar_venda, listar_produtos_por_lucro, cadastrar_produto, excluir_produto_por_id

def gerenciador():
  print("⚙️ Aplicando modificações...")

  # Exemplo de criação de produto
  # cadastrar_produto("Milho Verde", 2999, 5000, 100)

  # Exemplo de edição de produto
  #resultado = editar_produto_por_id(1, "Semente de Girassol", 3299, 1000, 80)
  #print(resultado)

  # Exemplo de venda de produto
  #vender_produto = registrar_venda(3, 5, 5000)
  #print(vender_produto)

  # Exemplo de exclusão de produto
  #resultado = excluir_produto_por_id(4)
  #print(resultado)

  # Exemplo de listagem por lucro nas vendas
  # listar_produtos_por_lucro()

gerenciador()