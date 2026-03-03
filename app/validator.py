def validate_sql(sql):
    sql_lower = sql.lower().strip()

    if not sql_lower.startswith("select"):
        raise Exception("Only SELECT allowed")

    forbidden = ["delete", "update", "insert", "drop", "alter"]

    for word in forbidden:
        if word in sql_lower:
            raise Exception("Forbidden SQL detected")

    return True