import sqlite3
from database import connect_db


def adicionar_pedido(cliente_id, produto, valor, data):
    # Função para inserir um novo pedido, verificando se o cliente existe, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        # 1 - Verificando se o cliente existe
        cursor.execute('SELECT id FROM clientes WHERE id = ?', (cliente_id,))
        if cursor.fetchone() is None:
            print(f"\nERRO: Não é possível adicionar o pedido. Cliente com ID {cliente_id} não encontrado.")
            return

        # 2 - Inserindo o pedido
        cursor.execute('''
            INSERT INTO pedidos (cliente_id, produto, valor, data)
            VALUES (?, ?, ?, ?)
        ''', (cliente_id, produto, valor, data))
        conn.commit()
        print(f"\nPedido de '{produto}' (R$ {valor:.2f}) adicionado com sucesso para o Cliente ID {cliente_id}!")
    except sqlite3.Error as e:
        print(f"\nErro ao adicionar pedido: {e}")
    finally:
        if conn:
            conn.close()


def listar_pedidos():
    # Função para mostrar todos os pedidos cadastrados, mostrando só os IDs e dados básicos.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT id, cliente_id, produto, valor, data FROM pedidos ORDER BY data DESC')
        pedidos = cursor.fetchall()

        if not pedidos:
            print("\nNenhum pedido cadastrado.")
            return

        print("\n--- LISTA DE PEDIDOS ---")
        for pedido in pedidos:
            # pedido é uma tupla: (id, cliente_id, produto, valor, data)
            print(
                f"ID: {pedido[0]} | Cliente ID: {pedido[1]} | Produto: {pedido[2]:<20} | Valor: R$ {pedido[3]:.2f} | Data: {pedido[4]}")
        print("---------------------------------")

    except sqlite3.Error as e:
        print(f"\nErro ao listar pedidos: {e}")
    finally:
        if conn:
            conn.close()


def atualizar_pedido(pedido_id, produto=None, valor=None, data=None):
    # Função para atualizar os dados de um pedido pelo ID, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()

    sets = []
    params = []

    if produto:
        sets.append("produto = ?")
        params.append(produto)
    if valor is not None:
        sets.append("valor = ?")
        params.append(valor)
    if data:
        sets.append("data = ?")
        params.append(data)

    if not sets:
        print("\nNenhum dado para atualizar foi fornecido.")
        return

    params.append(pedido_id)
    query = f"UPDATE pedidos SET {', '.join(sets)} WHERE id = ?" # Variável que armazena a query sql.

    try:
        cursor.execute(query, params)
        conn.commit()
        if cursor.rowcount > 0:
            print(f"\nPedido ID {pedido_id} atualizado com sucesso!")
        else:
            print(f"\nERRO: Pedido com ID {pedido_id} não encontrado.")
    except sqlite3.Error as e:
        print(f"\nErro ao atualizar pedido: {e}")
    finally:
        if conn:
            conn.close()


def deletar_pedido(pedido_id):
    # Função para deletar um pedido pelo ID, com tratamento de erros.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute('DELETE FROM pedidos WHERE id = ?', (pedido_id,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"\nPedido ID {pedido_id} deletado com sucesso!")
        else:
            print(f"\nERRO: Pedido com ID {pedido_id} não encontrado.")
    except sqlite3.Error as e:
        print(f"\nErro ao deletar pedido: {e}")
    finally:
        if conn:
            conn.close()


def listar_pedidos_com_clientes():
    # Função que nos trarar um relátorio de todos os pedidos, incluindo o nome do cliente que o fez.

    conn = connect_db()
    cursor = conn.cursor()
    try:
        # Uso do INNER JOIN para combinar dados das duas tabelas
        cursor.execute('''
            SELECT 
                p.id, 
                c.nome AS nome_cliente, 
                p.produto, 
                p.valor, 
                p.data
            FROM 
                pedidos p
            INNER JOIN 
                clientes c ON p.cliente_id = c.id
            ORDER BY 
                p.data DESC
        ''')
        pedidos_relacionados = cursor.fetchall()

        if not pedidos_relacionados:
            print("\nNenhum pedido cadastrado.")
            return

        print("\n--- RELATÓRIO DE PEDIDOS POR CLIENTE ---")
        print(f"{'ID Pedido':<10} | {'Cliente':<25} | {'Produto':<25} | {'Valor':<10} | {'Data':<10}")
        print("-" * 85) # Cria 85 tracinhos.
        for pedido in pedidos_relacionados:
            # pedido é uma tupla: (id_pedido, nome_cliente, produto, valor, data)
            print(f"{pedido[0]:<10} | {pedido[1]:<25} | {pedido[2]:<25} | R$ {pedido[3]:<5.2f} | {pedido[4]:<10}")
        print("---------------------------------------")

    except sqlite3.Error as e:
        print(f"\nErro ao listar pedidos relacionados: {e}")
    finally:
        if conn:
            conn.close()