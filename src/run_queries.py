import sqlite3

def run_queries(db_path, sql_path):
    conn = sqlite3.connect(db_path)
    text = open(sql_path).read()
    results = []
    for query in text.split(";"):
        if query.strip():
            results.append(conn.execute(query).fetchall())
    conn.close()
    return results

if __name__ == "__main__":
    for rows in run_queries("data/expenses.db", "sql/queries.sql"):
        print(rows)