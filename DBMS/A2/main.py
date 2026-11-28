import os
import re
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "cricket.db")

MATCHES = [
    (2475, "Austrilia", "India", "Melbourn", "10-FEB-08", "Team2"),
    (2576, "India", "Srilanka", "Adeliaide", "19-FEB-08", "Team1"),
    (2677, "Austrilia", "India", "Sydney", "02-MAR-08", "Team1"),
    (2778, "Austrilia", "Srilanka", "Brisbane", "04-MAR-08", "Team2"),
    (2879, "Srilanka", "India", "Colombo", "27-AUG-08", "Team2"),
]

PLAYERS = [
    (49001, "Tendulkar", "Sachin", "India", 1973, "Mumbai", 1986),
    (49002, "Dravid", "Rahul", "India", 1973, "Indore", 1996),
    (59001, "Vass", "Chaminda", "Srilanka", 1974, "Mattumagala", 1994),
    (59002, "Jayasuriya", "Sanath", "Srilanka", 1969, "Matara", 1991),
    (69001, "Lee", "Brett", "Austrilia", 1976, "Wollongong", 1999),
    (69002, "Symonds", "Andrew", "Austrilia", 1975, "Birminghum", 2004),
]

BOWLING = [
    (2576, 59001, 8.0, 3, 58, 1),
    (2677, 69001, 10.0, 1, 27, 3),
    (2879, 49002, 7.0, 0, 44, 0),
    (2576, 49001, 3.0, 2, 15, 1),
    (2778, 59001, 7.0, 1, 20, 5),
]

BATTING = [
    (2677, 49001, 60),
    (2778, 59002, 71),
    (2879, 59001, 60),
    (2778, 69002, 17),
    (2879, 59002, 45),
    (2576, 49001, 36),
    (2475, 49002, 72),
]


def create_tables(conn):
    schema_file = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_file, "r") as f:
        conn.executescript(f.read())


def insert_data(conn):
    cur = conn.cursor()
    cur.executemany("INSERT OR IGNORE INTO Match VALUES (?, ?, ?, ?, ?, ?)", MATCHES)
    cur.executemany("INSERT OR IGNORE INTO Player VALUES (?, ?, ?, ?, ?, ?, ?)", PLAYERS)
    cur.executemany("INSERT OR IGNORE INTO Bowling VALUES (?, ?, ?, ?, ?, ?)", BOWLING)
    cur.executemany("INSERT OR IGNORE INTO Batting VALUES (?, ?, ?)", BATTING)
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
