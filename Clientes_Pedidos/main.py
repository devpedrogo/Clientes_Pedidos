# Importando as funcões dos outros arquivos do projeto
import datetime # Para trabalharmos com a data do sistema
from database import criar_tabelas
from clientes import adicionar_cliente, atualizar_cliente, listar_clientes, deletar_cliente
from pedidos import adicionar_pedido, atualizar_pedido, listar_pedidos, listar_pedidos_com_clientes, deletar_pedido


def gerenciar_clientes():
    # Função que cria um menu para operações CRUD na tabela clientes, com tratamento de erros

    while True:
        print("\n=== GERENCIAR CLIENTES ===")
        print("1. Cadastrar Novo Cliente")
        print("2. Listar Todos os Clientes")
        print("3. Atualizar Dados do Cliente")
        print("4. Deletar Cliente")
        print("0. Voltar ao Menu Principal")

        opcao = input("Escolha uma opção: ")

        try:
            if opcao == '1':
                nome = input("Nome do Cliente: ")
                email = input("Email do Cliente (ÚNICO): ")
                telefone = input("Telefone do Cliente: ")
                adicionar_cliente(nome, email, telefone)

            elif opcao == '2':
                listar_clientes()

            elif opcao == '3':
                listar_clientes()
                cliente_id = int(input("ID do cliente para atualizar: "))
                nome = input("Novo nome (deixe vazio para manter): ")
                email = input("Novo email (deixe vazio para manter): ")
                telefone = input("Novo telefone (deixe vazio para manter): ")

                # Passa None se a entrada estiver vazia para a função atualizar
                atualizar_cliente(
                    cliente_id,
                    nome if nome else None,
                    email if email else None,
                    telefone if telefone else None
                )

            elif opcao == '4':
                listar_clientes()
                cliente_id = int(input("ID do cliente para DELETAR: "))

                deletar_cliente(cliente_id)

            elif opcao == '0':
                break

            else:
                print("Opção inválida. Tente novamente.")

        except ValueError:
            print("\nEntrada inválida. Certifique-se de digitar um número para o ID.")


def gerenciar_pedidos():
    # Função que cria um menu para operações CRUD na tabela pedidos, com tratamento de erros

    while True:
        print("\n=== GERENCIAR PEDIDOS ===")
        print("1. Cadastrar Novo Pedido")
        print("2. Listar Todos os Pedidos (Relatório Completo)")
        print("3. Atualizar Pedido")
        print("4. Deletar Pedido")
        print("0. Voltar ao Menu Principal")

        opcao = input("Escolha uma opção: ")

        try:
            if opcao == '1':
                listar_clientes()
                cliente_id = int(input("ID do Cliente (obrigatório): "))
                produto = input("Nome do Produto: ")
                valor = float(input("Valor do Pedido (ex: 123.45): "))
                # Usa a data atual como padrão
                data = datetime.date.today().strftime("%Y-%m-%d")
                print(f"Data do pedido definida como hoje: {data}")

                adicionar_pedido(cliente_id, produto, valor, data)

            elif opcao == '2':
                listar_pedidos_com_clientes()

            elif opcao == '3':
                listar_pedidos()
                pedido_id = int(input("ID do pedido para atualizar: "))
                produto = input("Novo produto (deixe vazio para manter): ")
                valor_str = input("Novo valor (deixe vazio para manter): ")
                data = input("Nova data (YYYY-MM-DD, deixe vazio para manter): ")

                # Trata o valor para aceitar strings vazias
                valor = float(valor_str) if valor_str else None

                atualizar_pedido(
                    pedido_id,
                    produto if produto else None,
                    valor,
                    data if data else None
                )

            elif opcao == '4':
                listar_pedidos()
                pedido_id = int(input("ID do pedido para DELETAR: "))
                deletar_pedido(pedido_id)

            elif opcao == '0':
                break

            else:
                print("Opção inválida. Tente novamente.")

        except ValueError:
            print("\nEntrada inválida. Certifique-se de digitar números onde for solicitado (ID e Valor).")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")


def menu_principal():
    # Função principal que inicia a aplicação e exibe o menu principal

    criar_tabelas()  # Garante que o DB e as tabelas existam

    while True:
        print("\n==================================")
        print("   SISTEMA DE CADASTRO E PEDIDOS   ")
        print("==================================")
        print("1. Gerenciar Clientes")
        print("2. Gerenciar Pedidos")
        print("0. Sair")
        print("----------------------------------")

        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            gerenciar_clientes()
        elif escolha == '2':
            gerenciar_pedidos()
        elif escolha == '0':
            print("\nSaindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida. Por favor, escolha 1, 2 ou 0.")


if __name__ == '__main__':
    # Chama a funcão principal e inicia a aplicação
    menu_principal()