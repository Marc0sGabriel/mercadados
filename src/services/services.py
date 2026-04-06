from database.conexao import conectar_banco

def cadastrar_produto(nome: str, custo: int, preco: int, estoque_atual: int):
  conn, cursor = conectar_banco()
  cursor.execute('''
    INSERT INTO produtos (nome, custo, preco, estoque_atual) VALUES (?, ?, ?, ?)
  ''', (nome, custo, preco, estoque_atual))
  
  conn.commit()
  conn.close()
  return "Produto cadastrado com sucesso"

def listar_produtos():
  conn, cursor = conectar_banco()
  cursor.execute("SELECT * FROM produtos")
  produtos = cursor.fetchall()
  conn.close()
  
  return produtos

# Função para registrar uma venda
def registrar_venda(produto_id: int, quantidade: int, valor_unitario: int):
  conn, cursor = conectar_banco()

  # 1) Cria a venda
  cursor.execute("""
      INSERT INTO vendas (data_venda) VALUES (datetime('now'))
  """)
  
  venda_id = cursor.lastrowid # id da venda mais recente
  
  # 2) Insere o item da venda
  cursor.execute("""
      INSERT INTO item_venda (produto_id, quantidade, venda_id, valor_unitario)
      VALUES (?, ?, ?, ?)
  """,(produto_id, quantidade, venda_id, valor_unitario))

  # 3) Atualiza o estoque do produto
  cursor.execute("""
        UPDATE produtos
        SET estoque_atual = estoque_atual - ?
        WHERE id = ?
  """,(quantidade, produto_id))

  conn.commit()
  conn.close()
  return "🤑 Venda registrada com sucesso"

# Ranqueia produtos por lucro nas vendas
def listar_produtos_por_lucro():
  conn, cursor = conectar_banco()
  cursor.execute("""
    SELECT
      p.nome,
      SUM(iv.quantidade) AS quantidade_vendida,
      SUM((iv.valor_unitario - p.custo) * iv.quantidade) AS lucro_total_vendas
    FROM produtos p
    JOIN item_venda iv ON p.id = iv.produto_id
    GROUP BY p.id, p.nome, p.custo, p.estoque_atual
    ORDER BY lucro_total_vendas DESC
  """)
  produtos = cursor.fetchall()
  conn.close()

  return produtos

# Função para editar um produto
def editar_produto_por_id(id: int, nome: str, preco: int, custo: int, estoque_atual: int):
  conn, cursor = conectar_banco()
  cursor.execute("""
    UPDATE produtos
    SET nome = ?, preco = ?, custo = ?, estoque_atual = ?
    WHERE id = ?
  """, (nome, preco, custo, estoque_atual, id))
  
  conn.commit()
  conn.close()
  return "✅ Produto editado com sucesso"

# Função para excluir um produto
def excluir_produto_por_id(id: int):
  conn, cursor = conectar_banco()

  # Deleta primeiro os itens de venda relacionados a esse produto para evitar violação de chave estrangeira
  cursor.execute("DELETE FROM item_venda WHERE produto_id = ?", (id,))

  # Depois de deletar os itens de venda, podemos deletar o produto
  cursor.execute("DELETE FROM produtos WHERE id = ?", (id,))
  
  conn.commit()
  conn.close()
  return "🚮 Produto excluído com sucesso"

# Função para encontrar um produto por ID
def encontrar_produto_por_id(id: int):
  conn, cursor = conectar_banco()
  cursor.execute("""
    SELECT * FROM produtos
    WHERE id = ?
  """, (id,))
  
  produto = cursor.fetchone()
  conn.close()
  
  return produto


def listar_lucro_por_dia():
    conn, cursor = conectar_banco()
    cursor.execute("""
        SELECT
            v.data_venda,
            SUM((iv.valor_unitario - p.custo) * iv.quantidade) AS lucro_total_dia_centavos
        FROM vendas v
        JOIN item_venda iv ON v.id = iv.venda_id
        JOIN produtos p ON p.id = iv.produto_id
        GROUP BY v.data_venda
        ORDER BY v.data_venda
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows