
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")
cursor = conn.cursor()

with open("sql/queries.sql", "r") as file:
    sql_content = file.read()

queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

for i, query in enumerate(queries, start=1):
    print(f"\nQUERY {i}")
    print("-" * 60)

    try:
        cursor.execute(query)
        rows = cursor.fetchall()

        if cursor.description:
            columns = [col[0] for col in cursor.description]
            print(columns)

        for row in rows[:10]:
            print(row)

        print(f"Total rows returned: {len(rows)}")

    except sqlite3.Error as e:
        print("ERROR:", e)

conn.close()
