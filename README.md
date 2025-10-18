# 🛒 Sistema de Cadastro de Clientes e Pedidos

Este é um projeto simples desenvolvido em Python para gerenciar o cadastro de clientes e o registro de seus pedidos, utilizando o banco de dados leve **SQLite3**.

O objetivo foi implementar um sistema completo de gerenciamento de dados via terminal, seguindo os princípios básicos de banco de dados relacional.

## ✨ Funcionalidades

O sistema oferece uma interface de menu no terminal para gerenciar as duas entidades principais: Clientes e Pedidos.

| Tabela | Operações (CRUD) |
| :--- | :--- |
| **Clientes** | Cadastrar, Listar, Atualizar e Deletar Clientes. |
| **Pedidos** | Cadastrar, Listar, Atualizar e Deletar Pedidos. |

### 🔗 Relação Chave: Relatório de Pedidos

A principal funcionalidade de consulta permite visualizar todos os pedidos e, crucialmente, **exibe o nome do cliente associado a cada pedido**, graças ao relacionamento entre as tabelas.

## ⚙️ Tecnologias Utilizadas

* **Linguagem de Programação:** Python
* **Banco de Dados:** SQLite3 (nativo do Python, não requer instalação extra)
* **Módulos:** `sqlite3` e `datetime`
