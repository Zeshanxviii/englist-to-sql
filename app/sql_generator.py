from app.llm import generate

def build_prompt(user_input, schema):
    return f"""
You are a MySQL expert.

Database schema:
{schema}

Rules:
- Only generate SELECT queries.
- No DELETE, UPDATE, DROP.
- Return only SQL.

User question:
{user_input}
"""

def generate_sql(user_input, schema):
    prompt = build_prompt(user_input, schema)
    return generate(prompt)