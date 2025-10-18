import sqlite3
from database import connect_db

def adicionar_cliente(nome, email, telefone):
    # Função para inserir um novo cliente no banco de dados, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO clientes (nome, email, telefone)
            VALUES (?, ?, ?)
        ''', (nome, email, telefone))
        conn.commit()
        print(f"\nCliente '{nome}' adicionado com sucesso!")
    except sqlite3.IntegrityError:
        print("\nERRO: O email fornecido já está cadastrado.")
    except sqlite3.Error as e:
        print(f"\nErro ao adicionar cliente: {e}")
    finally:
        if conn:
            conn.close()


def listar_clientes():
    # Função que mostra todos os clientes cadastrados, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT * FROM clientes ORDER BY nome')
        clientes = cursor.fetchall()

        if not clientes:
            print("\nNenhum cliente cadastrado.")
            return

        print("\n--- LISTA DE CLIENTES ---")
        for cliente in clientes:
            # cliente é uma tupla: (id, nome, email, telefone)
            print(f"ID: {cliente[0]} | Nome: {cliente[1]:<20} | Email: {cliente[2]:<30} | Telefone: {cliente[3]}")
        print("------------------------")

    except sqlite3.Error as e:
        print(f"\nErro ao listar clientes: {e}")
    finally:
        if conn:
            conn.close()


def atualizar_cliente(cliente_id, nome=None, email=None, telefone=None):
    # Função para atualizar os dados de um cliente pelo ID, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()

    # Prepara a query e os parâmetros dinamicamente
    sets = []
    params = []

    if nome:
        sets.append("nome = ?")
        params.append(nome)
    if email:
        sets.append("email = ?")
        params.append(email)
    if telefone:
        sets.append("telefone = ?")
        params.append(telefone)

    if not sets:
        print("\nNenhum dado para atualizar foi fornecido.")
        return

    params.append(cliente_id)

    query = f"UPDATE clientes SET {', '.join(sets)} WHERE id = ?" # Variável que armazena a query sql.

    try:
        cursor.execute(query, params)
        conn.commit()
        if cursor.rowcount > 0:
            print(f"\nCliente ID {cliente_id} atualizado com sucesso!")
        else:
            print(f"\nERRO: Cliente com ID {cliente_id} não encontrado.")
    except sqlite3.IntegrityError:
        print("\nERRO: O email fornecido já está sendo usado por outro cliente.")
    except sqlite3.Error as e:
        print(f"\nErro ao atualizar cliente: {e}")
    finally:
        if conn:
            conn.close()


def deletar_cliente(cliente_id):
    # Função para deletar um cliente pelo ID, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute('DELETE FROM clientes WHERE id = ?', (cliente_id,))
        conn.commit()
        if cursor.rowcount > 0:
            print(
                f"\nCliente ID {cliente_id} e seus pedidos associados foram DELETADOS com sucesso!")
        else:
            print(f"\nERRO: Cliente com ID {cliente_id} não encontrado.")
    except sqlite3.Error as e:
        print(f"\nErro ao deletar cliente: {e}")
    finally:
        if conn:
            conn.close()