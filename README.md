# API Project Delivery

API REST desenvolvida em **Python** com **FastAPI** para gerenciamento de usuários, autenticação e pedidos.

O projeto implementa uma estrutura básica de back-end para um sistema de pedidos, utilizando autenticação baseada em **JWT**, persistência de dados com **SQLAlchemy + SQLite** e controle de acesso entre usuários comuns e administradores.

## Funcionalidades

* Cadastro de usuários
* Autenticação de usuários
* Geração de Access Token e Refresh Token
* Autenticação utilizando JWT
* Criptografia de senhas com bcrypt
* Controle de acesso por usuário e administrador
* Criação de pedidos
* Cancelamento de pedidos
* Listagem de pedidos para administradores
* Adição de itens aos pedidos
* Cálculo automático do valor total dos pedidos
* Persistência de dados utilizando SQLite
* Estrutura preparada para utilização de migrations com Alembic
* Validação dos dados de entrada utilizando Pydantic

## Tecnologias utilizadas

* **Python**
* **FastAPI**
* **SQLAlchemy**
* **SQLite**
* **Pydantic**
* **JWT**
* **Passlib / bcrypt**
* **OAuth2**
* **Alembic**

## Estrutura do projeto

```text
APIPROJECTDELIVERY/
│
├── alembic/
│   ├── env.py
│   └── versions/
│
├── __pycache__/
│
├── auth_routes.py
├── order_routes.py
├── models.py
├── schemas.py
├── dependecies.py
├── security.py
├── manage.py
├── alembic.ini
├── banco.db
└── requirements.txt
```

### Principais arquivos

| Arquivo            | Responsabilidade                                        |
| ------------------ | ------------------------------------------------------- |
| `manage.py`        | Inicialização da aplicação FastAPI e registro das rotas |
| `auth_routes.py`   | Cadastro, login e renovação de tokens                   |
| `order_routes.py`  | Operações relacionadas aos pedidos                      |
| `models.py`        | Modelos do banco de dados                               |
| `schemas.py`       | Schemas de validação das requisições                    |
| `dependecies.py`   | Gerenciamento de sessões e autenticação                 |
| `security.py`      | Configurações de segurança, JWT e OAuth2                |
| `alembic.ini`      | Configuração das migrations                             |
| `alembic/`         | Estrutura para gerenciamento das migrations             |
| `banco.db`         | Banco de dados SQLite local                             |
| `requirements.txt` | Dependências do projeto                                 |

## Arquitetura

A aplicação está organizada em diferentes responsabilidades:

```text
                    ┌─────────────────────┐
                    │       FastAPI       │
                    │      manage.py      │
                    └──────────┬──────────┘
                               │
               ┌───────────────┴───────────────┐
               │                               │
        ┌──────▼──────┐                 ┌──────▼──────┐
        │ Auth Routes │                 │Order Routes │
        └──────┬──────┘                 └──────┬──────┘
               │                               │
               └───────────────┬───────────────┘
                               │
                        ┌──────▼──────┐
                        │ Dependencies│
                        │  / Security │
                        └──────┬──────┘
                               │
                        ┌──────▼──────┐
                        │ SQLAlchemy  │
                        └──────┬──────┘
                               │
                        ┌──────▼──────┐
                        │    SQLite   │
                        │   banco.db  │
                        └─────────────┘
```

## Modelo de dados

O sistema possui três entidades principais:

### Usuário

Representa os usuários cadastrados na aplicação.

Principais atributos:

* `id`
* `nome`
* `email`
* `senha`
* `ativo`
* `admin`

O campo `admin` determina se o usuário possui permissões administrativas.

### Pedido

Representa um pedido realizado por um usuário.

Principais atributos:

* `id`
* `status`
* `usuario`
* `preco`

Um pedido é criado inicialmente com o status `PENDENTE`.

### Item do pedido

Representa os produtos adicionados a um pedido.

Principais atributos:

* `id`
* `quantidade`
* `sabor`
* `tamanho`
* `preco_unitario`
* `pedido`

O valor total do pedido é calculado a partir da quantidade e do preço unitário de seus itens.

## Autenticação

A API utiliza **JWT (JSON Web Token)** para autenticação.

No login, o sistema gera:

* `access_token`
* `refresh_token`

O Access Token é utilizado para autenticar requisições protegidas.

O Refresh Token possui duração maior e pode ser utilizado para gerar um novo Access Token.

As senhas dos usuários não são armazenadas diretamente no banco. O projeto utiliza **bcrypt** para realizar o hash das senhas.

## Endpoints

### Autenticação

Base URL:

```text
/auth
```

#### Verificar rota de autenticação

```http
GET /auth/
```

Retorna uma mensagem de teste da área de autenticação.

#### Criar usuário

```http
POST /auth/created
```

Exemplo de requisição:

```json
{
  "nome": "João",
  "email": "joao@email.com",
  "senha": "123456",
  "ativo": true,
  "admin": false
}
```

#### Login

```http
POST /auth/login
```

Exemplo:

```json
{
  "email": "joao@email.com",
  "senha": "123456"
}
```

Retorno:

```json
{
  "access_token": "TOKEN",
  "refresh_token": "TOKEN",
  "token_type": "Bearer"
}
```

#### Login utilizando OAuth2

```http
POST /auth/login-form
```

Essa rota utiliza `OAuth2PasswordRequestForm`, permitindo integração com o fluxo de autenticação OAuth2 disponibilizado pelo FastAPI.

#### Renovar Access Token

```http
GET /auth/refresh
```

Requer autenticação utilizando o token apropriado.

---

## Pedidos

Base URL:

```text
/order
```

As rotas de pedidos são protegidas por autenticação.

### Criar pedido

```http
POST /order/createorder
```

Exemplo:

```json
{
  "usuario_id": 1
}
```

### Cancelar pedido

```http
POST /order/cancelar/{id_pedido}
```

O usuário pode cancelar seus próprios pedidos.

Administradores possuem permissão para cancelar pedidos de outros usuários.

### Listar pedidos

```http
GET /order/list
```

Essa operação é restrita a usuários administradores.

### Adicionar item ao pedido

```http
POST /order/adicionar/{id_pedido}
```

Exemplo:

```json
{
  "quantidade": 2,
  "sabor": "Chocolate",
  "tamanho": "Grande",
  "preco_unit": 25.0
}
```

Após a inclusão, o sistema recalcula o valor total do pedido.

## Banco de dados

O projeto utiliza **SQLite** através do SQLAlchemy.

A conexão atual utiliza o arquivo:

```text
banco.db
```

Os principais relacionamentos são:

```text
Usuario
   │
   │ 1:N
   ▼
Pedido
   │
   │ 1:N
   ▼
ItemPedido
```

Um usuário pode possuir diversos pedidos, enquanto cada pedido pode possuir diversos itens.

## Migrations

O projeto possui estrutura configurada para utilizar **Alembic** para controle de alterações no schema do banco de dados.

O arquivo `alembic/env.py` utiliza o `Base.metadata` definido nos modelos SQLAlchemy como `target_metadata`, permitindo a utilização de migrations e autogenerate.

Exemplo de comandos:

```bash
alembic revision --autogenerate -m "descricao_da_migration"
```

```bash
alembic upgrade head
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/viniciuscba04-hub/APIPROJECTDELIVERY.git
```

Entre no diretório:

```bash
cd APIPROJECTDELIVERY
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração das variáveis de ambiente

O módulo de segurança utiliza variáveis de ambiente para configurar a chave secreta, o algoritmo JWT e o tempo de expiração do Access Token.

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Importante:** não publique a `SECRET_KEY` no repositório.

## Executando a aplicação

A aplicação FastAPI está definida em `manage.py`.

Execute o servidor utilizando:

```bash
uvicorn manage:app --reload
```

Por padrão, a documentação interativa do FastAPI estará disponível em:

```text
http://127.0.0.1:8000/docs
```

A documentação alternativa estará disponível em:

```text
http://127.0.0.1:8000/redoc
```

## Documentação da API

O FastAPI gera automaticamente documentação interativa utilizando OpenAPI.

Acesse:

```text
/docs
```

Através da documentação é possível visualizar os endpoints, seus parâmetros e schemas, além de testar as requisições diretamente pelo navegador.

## Segurança

O projeto implementa alguns mecanismos de segurança:

* Hash de senhas utilizando bcrypt
* Autenticação baseada em JWT
* OAuth2 Bearer Token
* Controle de acesso por usuário
* Permissões administrativas
* Variáveis de ambiente para informações sensíveis
* Validação dos dados de entrada com Pydantic

## Pontos de atenção

O projeto está em desenvolvimento e possui alguns pontos que podem ser aprimorados antes de uma utilização em produção.

Entre eles:

* Atualizar e completar o `requirements.txt` com todas as dependências utilizadas diretamente pelo código.
* Adicionar um `.gitignore` para evitar arquivos como `__pycache__`, banco SQLite local e arquivos `.env`.
* Evitar versionar o arquivo `banco.db` caso o banco seja utilizado apenas para desenvolvimento.
* Implementar testes automatizados.
* Melhorar o tratamento e padronização das respostas da API.
* Utilizar códigos HTTP mais específicos para determinados erros de autorização e autenticação.
* Separar configurações de desenvolvimento e produção.
* Melhorar a validação e documentação dos endpoints.
* Revisar o fluxo de Access Token e Refresh Token.
* Adicionar documentação específica sobre o modelo de autorização.
* Configurar uma estratégia de deploy para ambientes de produção.

## Objetivo do projeto

O projeto tem como objetivo aplicar conceitos de desenvolvimento de APIs REST utilizando Python e FastAPI, incluindo:

* Desenvolvimento de endpoints
* Arquitetura de back-end
* ORM com SQLAlchemy
* Modelagem de banco de dados
* Autenticação e autorização
* JWT
* OAuth2
* Validação de dados
* Migrations
* Organização de código

## Status

**Em desenvolvimento.**

O projeto serve como implementação prática de uma API de gerenciamento de pedidos e como aplicação dos conceitos de desenvolvimento back-end com Python.

## Autor

**Marcos Vinicius Santos Santa**

GitHub: [@viniciuscba04-hub](https://github.com/viniciuscba04-hub)
