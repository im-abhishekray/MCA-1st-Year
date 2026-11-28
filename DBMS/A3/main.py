import os
import re
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "library.db")

CATEGORIES = [
    (1, "Programming"),
    (2, "Database"),
    (3, "Networking"),
    (4, "Artificial Intelligence"),
    (5, "Operating System"),
]

AUTHORS = [
    (101, "James Gosling"),
    (102, "Abraham Silberschatz"),
    (103, "Andrew Tanenbaum"),
    (104, "Stuart Russell"),
    (105, "Dennis Ritchie"),
    (106, "Bjarne Stroustrup"),
]

BOOKS = [
    (1, "Java Programming", 1),
    (2, "DBMS Concepts", 2),
    (3, "Computer Networks", 3),
    (4, "Artificial Intelligence", 4),
    (5, "Operating System Concepts", 5),
    (6, "C Programming", 1),
    (7, "Advanced DBMS", 2),
]

BOOK_AUTHORS = [
    (1, 101),
    (2, 102),
    (3, 103),
    (4, 104),
    (5, 102),
    (6, 105),
]

MEMBERS = [
    (201, "Rahul Sharma", "rahul@gmail.com", "9876543210", "2025-01-10"),
    (202, "Priya Das", "priya@gmail.com", "9876543211", "2025-02-15"),
    (203, "Amit Roy", "amit@gmail.com", "9876543212", "2025-03-10"),
    (204, "Sneha Paul", "sneha@gmail.com", "9876543213", "2025-04-12"),
    (205, "Arjun Sen", "arjun@gmail.com", "9876543214", "2025-05-20"),
    (206, "Neha Gupta", "neha@gmail.com", "9876543215", "2025-06-01"),
]

ISSUES = [
    (1001, 1, 201, "2025-01-10", "2025-01-20", "2025-01-18", 0, None),
    (1002, 2, 202, "2025-01-15", "2025-01-25", "2025-02-05", 110, "2025-02-05"),
    (1003, 1, 203, "2025-02-01", "2025-02-10", "2025-02-09", 0, None),
    (1004, 3, 201, "2025-02-10", "2025-02-20", "2025-02-18", 0, None),
    (1005, 4, 204, "2025-03-01", "2025-03-10", "2025-03-25", 150, "2025-03-25"),
    (1006, 5, 205, "2025-04-01", "2025-04-10", None, 0, None),
    (1007, 1, 201, "2025-05-01", "2025-05-10", "2025-05-08", 0, None),
    (1008, 6, 201, "2025-06-01", "2025-06-10", "2025-06-09", 0, None),
]


def create_tables(conn):
    schema_file = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_file, "r") as f:
        conn.executescript(f.read())


def insert_data(conn):
    cur = conn.cursor()
    cur.executemany("INSERT OR IGNORE INTO CATEGORY VALUES (?, ?)", CATEGORIES)
    cur.executemany("INSERT OR IGNORE INTO AUTHOR VALUES (?, ?)", AUTHORS)
    cur.executemany("INSERT OR IGNORE INTO BOOK VALUES (?, ?, ?)", BOOKS)
    cur.executemany("INSERT OR IGNORE INTO BOOK_AUTHOR VALUES (?, ?)", BOOK_AUTHORS)
    cur.executemany("INSERT OR IGNORE INTO MEMBER VALUES (?, ?, ?, ?, ?)", MEMBERS)
    cur.executemany("INSERT OR IGNORE INTO ISSUE VALUES (?, ?, ?, ?, ?, ?, ?, ?)", ISSUES)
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
