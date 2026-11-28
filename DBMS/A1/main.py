import os
import re
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "student.db")

DEPARTMENTS = [
    (1, "Information technology", "Kolkata"),
    (2, "Electrical", "Barasat"),
    (3, "Civil", "Barasat"),
    (4, "Mechanical", "Kolkata"),
    (5, "Electronics", "Barasat"),
]

STUDENTS = [
    ("BWU/BIT/19/01", "Ankur Das", 1, 1, "271210011", "M"),
    ("BWU/BIT/19/02", "Kamal Saha", 1, 1, "2321222211", "M"),
    ("BWU/BIT/19/03", "Ankita Banerjee", 1, 1, "1121213311", "F"),
    ("BWU/BEE/19/01", "Kamal Nandy", 2, 3, "1231233344", "F"),
    ("BWU/BCE/19/08", "Amit Saha", 3, 3, "4536677667", "M"),
    ("BWU/BEE/19/014", "Avijit Ghosh", 2, 1, "3232327643", "M"),
    ("BWU/BEE/19/09", "Ganesh Sill", 2, 3, "1242447644", "M"),
    ("BWU/BCE/19/05", "Sheta Thakur", 3, 1, "6463426789", "F"),
    ("BWU/BCE/19/012", "Puja Patra", 3, 3, "3286562345", "F"),
    ("BWU/BEE/19/015", "Kamal Halder", 2, 3, "2574225678", "F"),
    ("BWU/BME/19/06", "Kiran das", 5, 1, "7541242345", "F"),
]


def create_tables(conn):
    schema_file = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_file, "r") as f:
        conn.executescript(f.read())


def insert_data(conn):
    cur = conn.cursor()
    cur.executemany("INSERT OR IGNORE INTO DEPARTMENT VALUES (?, ?, ?)", DEPARTMENTS)
    cur.executemany("INSERT OR IGNORE INTO STUD_MEMBER VALUES (?, ?, ?, ?, ?, ?)", STUDENTS)
    conn.commit()


def load_queries():
    query_file = os.path.join(os.path.dirname(__file__), "queries.sql")
    with open(query_file, "r") as f:
        content = f.read()

    blocks = re.split(r"\n\s*\n", content.strip())
    questions = []
    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue
        title = lines[0].lstrip("-").strip() if lines[0].startswith("--") else "Query"
        sql = "\n".join(line for line in lines if not line.startswith("--"))
        if sql:
            questions.append((title, sql))
    return questions


def print_table(headers, rows):
    widths = [max(len(str(h)), max((len(str(row[i])) for row in rows), default=0)) + 2 for i, h in enumerate(headers)]
    print(" | ".join(f"{h:<{widths[i]}}" for i, h in enumerate(headers)))
    print("-+-".join("-" * widths[i] for i in range(len(headers))))
    if not rows:
        print("(No records found)")
    for row in rows:
        print(" | ".join(f"{str(val):<{widths[i]}}" for i, val in enumerate(row)))


def run_queries(conn):
    cur = conn.cursor()
    for title, sql in load_queries():
        print("\n" + "=" * 70)
        print(title)
        print("=" * 70)
        cur.execute(sql)
        rows = cur.fetchall()
        headers = [d[0] for d in cur.description]
        print_table(headers, rows)


def main():
    conn = sqlite3.connect(DB_PATH)
    create_tables(conn)
    insert_data(conn)
    run_queries(conn)
    conn.close()


if __name__ == "__main__":
    main()
