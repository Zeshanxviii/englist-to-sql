from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine
from app.sql_generator import generate_sql
from app.validator import validate_sql

app = FastAPI()

SCHEMA = """
users(id, name, email, created_at)
orders(id, user_id, product_id, amount, order_date)
products(id, name, category)
"""

@app.post("/query")
def query(user_input: str):
    sql = generate_sql(user_input, SCHEMA)
    validate_sql(sql)

    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = [dict(row) for row in result]

    return {
        "sql": sql,
        "results": rows
    }

 