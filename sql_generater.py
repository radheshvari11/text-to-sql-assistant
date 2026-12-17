"""Turns a plain-English question into SQL using Gemini, then runs it safely."""
import os
import re

from dotenv import load_dotenv
from google import genai

from database import get_schema, run_query
from prompts import RETRY_PROMPT, SQL_PROMPT

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
MAX_RETRIES = 2
FORBIDDEN = re.compile(
    r"\b(insert|update|delete|drop|alter|create|replace|attach|detach|pragma|truncate)\b",
    re.IGNORECASE,
)


def _client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")
    return genai.Client(api_key=api_key)


def clean_sql(text: str) -> str:
    """Removes markdown fences and extra whitespace from the model output."""
    text = re.sub(r"```(?:sql)?", "", text, flags=re.IGNORECASE).replace("```", "")
    return text.strip().rstrip(";").strip()


def is_safe(sql: str) -> bool:
    """Allow only a single read-only SELECT / WITH query."""
    if ";" in sql:
        return False
    if not sql.lower().startswith(("select", "with")):
        return False
    return not FORBIDDEN.search(sql)


def _ask_gemini(prompt: str) -> str:
    response = _client().models.generate_content(model=MODEL, contents=prompt)
    return clean_sql(response.text or "")


def answer_question(question: str) -> dict:
    """Returns {"sql": str, "df": DataFrame | None, "error": str | None}."""
    schema = get_schema()
    sql = _ask_gemini(SQL_PROMPT.format(schema=schema, question=question))
    error = None

    for _ in range(MAX_RETRIES + 1):
        if not is_safe(sql):
            return {"sql": sql, "df": None, "error": "Blocked: only read-only SELECT queries are allowed."}
        try:
            df = run_query(sql)
            return {"sql": sql, "df": df, "error": None}
        except Exception as e:  # SQL error -> ask Gemini to fix it
            error = str(e)
            sql = _ask_gemini(
                RETRY_PROMPT.format(question=question, sql=sql, error=error, schema=schema)
            )

    return {"sql": sql, "df": None, "error": f"Could not produce a working query. Last error: {error}"}
