# Desafio Técnico: Data Intelligence - Backend

Este repositório contém a implementação do backend para o Desafio Técnico de Data Intelligence. A aplicação traduz perguntas em linguagem natural para consultas SQL, executa as consultas contra um banco de dados SQLite e retorna os resultados estruturados juntamente com um resumo textual gerado por IA.

## 🏗 Arquitetura

O projeto foi construído seguindo os princípios da **Clean Architecture** (Arquitetura Limpa) e **SOLID**, garantindo baixo acoplamento, alta coesão e facilidade de manutenção e testes.

O código está estruturado nas seguintes camadas:

*   **Domain (`app/domain`):** Contém as entidades de negócio (ex: `Sale`) e as interfaces abstratas (Ports) para comunicação com o mundo externo (`SaleRepository`, `AIService`). Esta camada não possui dependências externas.
*   **Application (`app/application`):** Contém os casos de uso (Use Cases) que orquestram a lógica de negócio, como `ask_question.py`. Depende apenas da camada de domínio.
*   **Infrastructure (`app/infrastructure`):** Implementações concretas dos Ports definidos no domínio. Contém a integração com o SQLite e a comunicação com o Google Gemini SDK.
*   **API (`app/api`):** A camada mais externa, responsável por expor os endpoints HTTP usando FastAPI, roteamento, validação de schemas (Pydantic) e injeção de dependências.

## 🛠 Tecnologias Utilizadas

*   **Python 3.10+**
*   **FastAPI:** Framework web para construção da API.
*   **Pydantic:** Validação de dados e configuração.
*   **SQLite:** Banco de dados relacional leve (modo somente leitura para segurança).
*   **Google Gemini SDK (`google-genai`):** Integração com o modelo LLM para geração de SQL e análises.

## 🔒 Segurança

A aplicação implementa dupla validação de segurança para evitar ataques ao banco de dados:
1.  **Validação na Camada de Aplicação:** Os comandos SQL gerados pela IA são validados via Regex para garantir que sejam apenas comandos `SELECT`. Palavras-chave destrutivas (`INSERT`, `UPDATE`, `DELETE`, `DROP`, etc.) são bloqueadas.
2.  **Proteção na Camada de Infraestrutura:** A conexão com o banco de dados SQLite é aberta explicitamente em modo **somente leitura** (`?mode=ro`).

## 🚀 Como Executar o Projeto

Siga as instruções abaixo para rodar o backend localmente:

### 1. Requisitos

*   Python 3.10 ou superior
*   Chave de API do Google Gemini

### 2. Instalação e Configuração

Clone o repositório e acesse a pasta do projeto. Crie um ambiente virtual (recomendado) e instale as dependências:

```bash
# Criação do ambiente virtual (opcional)
python3 -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Instalação das dependências
pip install -r requirements.txt
```

### 3. Geração do Banco de Dados Seed

Execute o script de seed para popular o banco de dados inicial:

```bash
python3 tools/database.py
```
*(O banco será gerado em `app/data/vendas_ficticias.db` caso esteja configurado)*

### 4. Variáveis de Ambiente

Copie o arquivo de exemplo de configuração e insira sua chave da API do Gemini:

```bash
cp .env.example .env
```
Edite o arquivo `.env` e adicione sua chave em `GEMINI_API_KEY`. Você também pode ajustar o caminho do banco de dados em `DATABASE_PATH` (ex: `app/data/vendas_ficticias.db`).

### 5. Executando o Servidor

Inicie a aplicação FastAPI usando o Uvicorn:

```bash
uvicorn app.main:app --reload
```

O servidor estará rodando em `http://localhost:8000`. A documentação interativa da API pode ser acessada em `http://localhost:8000/docs`.

## 🌐 Endpoints

### `GET /api/health`
Verifica a saúde da API.
*   **Resposta (200):** `{"status": "ok", "service": "Data Intelligence API"}`

### `POST /api/query`
Recebe uma pergunta em linguagem natural e retorna os resultados analíticos.
*   **Body (JSON):**
    ```json
    {
      "question": "Qual o produto mais vendido e sua quantidade?"
    }
    ```
*   **Resposta (200):**
    ```json
    {
      "question": "Qual o produto mais vendido e sua quantidade?",
      "sql_generated": "SELECT produto, SUM(quantidade) AS total_quantidade FROM vendas GROUP BY produto ORDER BY total_quantidade DESC LIMIT 1;",
      "columns": ["produto", "total_quantidade"],
      "rows": [
        ["Monitor 4K", 15]
      ],
      "summary": "O produto mais vendido foi o Monitor 4K, com um total de 15 unidades vendidas."
    }
    ```
