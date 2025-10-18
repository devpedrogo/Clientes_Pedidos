import sqlite3

DataBase = 'banco.db'

def connect_db():
    # Função que cria a conexão com o banco de dados e retorna essa conexão sempre que chamada.
    conn = sqlite3.connect(DataBase)
    return conn

def criar_tabelas():
    # Função que cria as tabelas clientes e pedidos, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()

    try:
        # 1 - Tabela Clientes
        cursor.execute('''
               CREATE TABLE IF NOT EXISTS clientes (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT NOT NULL,
                   email TEXT UNIQUE NOT NULL,
                   telefone TEXT
               )
           ''')

        # 2 - Tabela Pedidos (com Chave Estrangeira para clientes, com deleção e atualização em cascata)
        cursor.execute('''
               CREATE TABLE IF NOT EXISTS pedidos (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   cliente_id INTEGER NOT NULL,
                   produto TEXT NOT NULL,
                   valor REAL NOT NULL,
                   data TEXT NOT NULL,
                   FOREIGN KEY (cliente_id) REFERENCES clientes (id)
                       ON DELETE CASCADE
                       ON UPDATE CASCADE
               )
           ''')

        conn.commit()
        print("Tabelas criada com sucesso!")

    except sqlite3.Error as e:
        print(f"Erro ao criar as tabelas: {e}")
    finally:
        if conn:
            conn.close()