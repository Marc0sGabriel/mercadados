import sqlite3

def conectar_banco():
    # insira o caminho do banco de dados aqui
    conn = sqlite3.connect('dados_mercadinho.db')
    conn.execute("PRAGMA foreign_keys = ON") # Habilita o uso de chaves estrangeiras
    cursor = conn.cursor()
    return conn, cursor

def criar_tabela_produtos(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco INTEGER NOT NULL,
            custo INTEGER NOT NULL,
            estoque_atual INTEGER NOT NULL
        )
    ''')

def criar_tabela_vendas(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_venda TEXT NOT NULL
        )
    ''')

def criar_tabela_item_venda(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS item_venda (
            venda_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            valor_unitario INTEGER NOT NULL,
            FOREIGN KEY (venda_id) REFERENCES vendas (id),
            FOREIGN KEY (produto_id) REFERENCES produtos (id)
        )
    ''')

def criar_tabelas():
    conn, cursor = conectar_banco()

    criar_tabela_produtos(cursor)
    criar_tabela_vendas(cursor)
    criar_tabela_item_venda(cursor)
    
    conn.commit()
    conn.close()
criar_tabelas()

