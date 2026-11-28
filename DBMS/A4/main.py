import os
import re
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "banking.db")

CUSTOMERS = [
    (1, "Rahul Sharma", "Male", "Kolkata", "9876543210"),
    (2, "Priya Das", "Female", "Kolkata", "9876543211"),
    (3, "Amit Roy", "Male", "Durgapur", "9876543212"),
    (4, "Sneha Paul", "Female", "Siliguri", "9876543213"),
    (5, "Arjun Sen", "Male", "Durgapur", "9876543214"),
]

BRANCHES = [
    (101, "Kolkata Main Branch", "Kolkata", "Mr. Das", "9000011111"),
    (102, "Durgapur Branch", "Durgapur", "Mr. Roy", "9000022222"),
    (103, "Barasat Branch", "Barasat", "Mr. Ghosh", "9000033333"),
]

ACCOUNTS = [
    (1001, 1, 101, "Savings", 75000.0, "2024-01-10"),
    (1002, 2, 101, "Savings", 45000.0, "2024-02-15"),
    (1003, 3, 102, "Current", 120000.0, "2024-03-20"),
    (1004, 4, 103, "Savings", 60000.0, "2024-04-10"),
    (1005, 5, 102, "Savings", 30000.0, "2024-05-01"),
    (1006, 1, 101, "Current", 50000.0, "2024-06-01"),
]

TRANSACTIONS = [
    (501, 1001, "Deposit", 15000.0, "2025-01-10"),
    (502, 1001, "Withdrawal", 5000.0, "2025-01-12"),
    (503, 1002, "Deposit", 20000.0, "2025-01-15"),
    (504, 1003, "Deposit", 50000.0, "2025-01-18"),
    (505, 1005, "Withdrawal", 8000.0, "2025-02-01"),
]

LOANS = [
    (201, "Home Loan", 500000.0, 1, 101),
    (202, "Car Loan", 300000.0, 2, 101),
    (203, "Education Loan", 200000.0, 4, 103),
]


def create_tables(conn):
    schema_file = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_file, "r") as f:
        conn.executescript(f.read())


def insert_data(conn):
    cur = conn.cursor()
    cur.executemany("INSERT OR IGNORE INTO CUSTOMER VALUES (?, ?, ?, ?, ?)", CUSTOMERS)
    cur.executemany("INSERT OR IGNORE INTO BRANCH VALUES (?, ?, ?, ?, ?)", BRANCHES)
    cur.executemany("INSERT OR IGNORE INTO ACCOUNT VALUES (?, ?, ?, ?, ?, ?)", ACCOUNTS)
    cur.executemany("INSERT OR IGNORE INTO BANK_TRANSACTION VALUES (?, ?, ?, ?, ?)", TRANSACTIONS)
    cur.executemany("INSERT OR IGNORE INTO LOAN VALUES (?, ?, ?, ?, ?)", LOANS)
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
