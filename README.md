# Helpdesk API

API para gerenciamento de usuários e chamados de suporte.

O projeto foi desenvolvido utilizando Python, Flask, SQLAlchemy e SQLite,
seguindo uma arquitetura em camadas.

## Tecnologias utilizadas

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- SQLite

## Arquitetura

O projeto está dividido nas seguintes camadas:

### Controllers

Responsáveis por:

- Receber requisições HTTP;
- Receber dados enviados pelo usuário;
- Chamar os Services;
- Retornar respostas JSON;
- Retornar os códigos HTTP.

### Services

Responsáveis por:

- Implementar as regras de negócio;
- Validar operações;
- Coordenar os Repositories.

### Repositories

Responsáveis por:

- Consultar o banco de dados;
- Inserir dados;
- Atualizar dados;
- Excluir dados;
- Utilizar SQLAlchemy.

### Models

Responsáveis pela definição das entidades do banco de dados.

## Estrutura do projeto

```text
a5/
│
├── controllers/
│   ├── __init__.py
│   ├── usuario_controller.py
│   └── chamado_controller.py
│
├── services/
│   ├── __init__.py
│   ├── usuario_service.py
│   └── chamado_service.py
│
├── repositories/
│   ├── __init__.py
│   ├── usuario_repository.py
│   └── chamado_repository.py
│
├── models/
│   ├── __init__.py
│   ├── usuario.py
│   └── chamado.py
│
├── database.py
├── app.py
├── requirements.txt
└── README.md