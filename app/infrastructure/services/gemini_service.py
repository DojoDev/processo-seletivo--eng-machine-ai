"""
Adaptador do Google Gemini.

Implementa a porta abstrata AIService usando a API do Google Gemini.
Encapsula todos os detalhes específicos do Gemini (chamadas de SDK,
formatação de prompt, parsing de resposta) por trás da interface de domínio.
"""

from google import genai

from app.domain.ports.ai_service import AIService

# Prompt de sistema que instrui o Gemini a atuar como gerador de SQL.
_SQL_SYSTEM_PROMPT = """Você é um assistente especialista em SQL para um banco de dados SQLite de vendas.

Regras obrigatórias:
1. Retorne APENAS a consulta SQL pura, sem explicações, sem markdown, sem crases.
2. Gere SOMENTE consultas SELECT (leitura). NUNCA gere INSERT, UPDATE, DELETE, DROP ou qualquer operação de escrita.
3. Use apenas as tabelas e colunas presentes no schema fornecido.
4. A coluna "data" está no formato 'YYYY-MM-DD' (texto ISO 8601).
5. Para comparações de datas, use operadores de string ou funções de data do SQLite.
6. Retorne resultados relevantes e concisos — use LIMIT quando apropriado.
7. Use aliases legíveis em português para as colunas (ex: AS "Total de Vendas").

Schema do banco de dados:
{schema}
"""

# Prompt de sistema para gerar resumos em linguagem natural.
_SUMMARY_SYSTEM_PROMPT = """Você é um analista de dados que responde perguntas de negócio.

Regras:
1. Responda em português brasileiro de forma clara e profissional.
2. Baseie sua resposta EXCLUSIVAMENTE nos dados fornecidos.
3. Inclua números e valores relevantes na resposta.
4. Seja conciso — máximo de 3-4 frases.
5. Se os dados estiverem vazios, informe que não foram encontrados resultados.
"""


class GeminiService(AIService):
    """Implementação concreta do serviço de IA usando o Google Gemini."""

    def __init__(self, api_key: str, model: str = "gemini-2.0-flash"):
        self._client = genai.Client(api_key=api_key)
        self._model = model

    def generate_sql(self, question: str, schema_ddl: str) -> str:
        """
        Envia uma pergunta de negócio ao Gemini e extrai a consulta SQL.

        Constrói um prompt de sistema contendo o DDL do banco de dados
        e instrui o Gemini a retornar apenas uma instrução SQL SELECT pura.
        """
        system_prompt = _SQL_SYSTEM_PROMPT.format(schema=schema_ddl)

        response = self._client.models.generate_content(
            model=self._model,
            contents=question,
            config=genai.types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.0,
            ),
        )

        return response.text.strip()

    def generate_summary(
        self, question: str, columns: list[str], rows: list[tuple]
    ) -> str:
        """
        Gera um resumo em linguagem natural dos resultados da consulta.

        Formata os dados como uma tabela simples e pede ao Gemini para
        produzir uma resposta analítica concisa em português.
        """
        # Formata os dados como uma tabela legível para o prompt.
        if not rows:
            data_text = "Nenhum resultado encontrado."
        else:
            header = " | ".join(columns)
            data_lines = [" | ".join(str(cell) for cell in row) for row in rows]
            data_text = f"{header}\n" + "\n".join(data_lines)

        user_prompt = (
            f"Pergunta do usuário: {question}\n\n"
            f"Dados retornados pela consulta:\n{data_text}\n\n"
            f"Forneça uma resposta analítica e concisa para a pergunta."
        )

        response = self._client.models.generate_content(
            model=self._model,
            contents=user_prompt,
            config=genai.types.GenerateContentConfig(
                system_instruction=_SUMMARY_SYSTEM_PROMPT,
                temperature=0.3,
            ),
        )

        return response.text.strip()