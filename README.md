# Gerenciador de Tarefas Domésticas

Uma aplicação web para gerenciar tarefas domésticas, permitindo o cadastro de usuários, atribuição de tarefas e acompanhamento do progresso.

## 🚧 Status do Projeto

> 🚧 Projeto em construção 🚧

## 📋 Funcionalidades

- **Gerenciamento de Usuários**:
  - Cadastro de usuários com nome, e-mail, senha e outras informações.
  - Edição e exclusão de usuários.
  - Login e logout.

- **Gerenciamento de Tarefas**:
  - Cadastro de tarefas com nome, descrição, frequência, prioridade e status.
  - Atribuição de tarefas a usuários.
  - Marcar tarefas como concluídas e reverter status, se necessário.
  - Histórico de tarefas concluídas.

- **Painel de Controle**:
  - Visualização de tarefas pendentes, em andamento e concluídas.
  - Resumo do status de todas as tarefas.

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 5.2.3
- **Frontend**: HTML, CSS (TailwindCSS)
- **Banco de Dados**: SQLite


## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.13 ou superior
- Docker (opcional, para execução em container)

### Passos

1. **Clone o repositório**:
   ```bash
   git clone <URL_DO_REPOSITORIO>
   cd gerenciador-de-tarefas

2. **Crie ative um ambiente virtual:**
    ```bash
    python -m venv .venv

    source .venv/bin/activate  # Linux/Mac

    .venv\Scripts\activate     # Windows

3. **Instale as dependências:**
    ```bash
    pip install -r requeroments.txt

4. **Configure as variáveis de ambiente:**

    Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

    ```bash
    # Exemplo de variáveis de ambiente
    NOME_DA_VARIAVEL=valor
    OUTRA_VARIAVEL=outro_valor

5. **Execute as migrações:**
    ```bash
    python manage.py migrate

6. **Inicie o servidor de desenvolvimento:**
    ```bash
    python manage.py runserver

Acesse a aplicação no seu navegador em  http://localhost:8000.

## Usando Docker
1. **Construa a imagem e inicie o container:**
    ```bash
    docker compose up -d
    ```

## 🧪 Testes

**Para rodar os testes, use o comando:**

```bash
python manage.py test


