"""Prompt text sent to Gemini."""

SQL_PROMPT = """You are an expert SQLite analyst.
Write ONE SQLite SELECT query that answers the user's question.

Database schema:
{schema}

Rules:
- Return ONLY the SQL query. No explanation, no markdown, no backticks.
- Use only the tables and columns shown in the schema.
- Only SELECT (or WITH ... SELECT) queries are allowed.
- Add LIMIT 100 unless the query is a single aggregate.
- Use SQLite syntax (e.g. strftime('%Y', column) for the year).

Question: {question}
"""

RETRY_PROMPT = """The SQL query below failed.

Question: {question}
Previous SQL: {sql}
Error: {error}

Database schema:
{schema}

Return a corrected SQLite SELECT query. Return ONLY the SQL, nothing else.
"""

