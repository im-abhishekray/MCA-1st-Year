import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "plsql.db")

EMPLOYEES = [
    (101, "Rahul Sharma", 30000.0),
    (102, "Priya Das", 45000.0),
    (103, "Amit Roy", 60000.0),
    (104, "Sneha Paul", 40000.0),
    (105, "Arjun Sen", 55000.0),
]


def create_tables(conn):
    schema_file = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_file, "r") as f:
        conn.executescript(f.read())


def insert_data(conn):
    cur = conn.cursor()
    cur.executemany("INSERT OR IGNORE INTO EMPLOYEE VALUES (?, ?, ?)", EMPLOYEES)
    conn.commit()


def plsql_factorial(n):
    print("=" * 70)
    print(f"Q1: PL/SQL Anonymous Block - Factorial Calculation (N = {n})")
    print("=" * 70)
    if n < 0:
        print("Factorial is not defined for negative numbers.")
        return None
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(f"Factorial of {n} is {fact}")
    return fact


def plsql_increase_salary(conn, emp_id):
    print("\n" + "=" * 70)
    print(f"Q2: Stored Procedure - INCREASE_SALARY(P_EMP_ID = {emp_id})")
    print("=" * 70)
    cur = conn.cursor()
    cur.execute("SELECT SALARY FROM EMPLOYEE WHERE EMP_ID = ?", (emp_id,))
    row = cur.fetchone()
    if not row:
        print(f"Employee ID {emp_id} not found.")
        return

    salary = row[0]
    if salary < 50000:
        new_salary = salary + (salary * 0.10)
        cur.execute("UPDATE EMPLOYEE SET SALARY = ? WHERE EMP_ID = ?", (new_salary, emp_id))
        conn.commit()
        print(f"Salary increased by 10% successfully for EMP_ID: {emp_id} (New Salary: {new_salary})")
    else:
        print(f"Salary is already 50,000 or above. No increment for EMP_ID: {emp_id} (Current: {salary})")


def print_employees(conn, title):
    cur = conn.cursor()
    cur.execute("SELECT * FROM EMPLOYEE")
    rows = cur.fetchall()
    headers = ["EMP_ID", "EMP_NAME", "SALARY"]
    widths = [max(len(h), max((len(str(r[i])) for r in rows), default=0)) + 2 for i, h in enumerate(headers)]
    print(f"\n{title}")
    print("-" * 45)
    print(" | ".join(f"{h:<{widths[i]}}" for i, h in enumerate(headers)))
    print("-+-".join("-" * widths[i] for i in range(len(headers))))
    for r in rows:
        print(" | ".join(f"{str(v):<{widths[i]}}" for i, v in enumerate(r)))


def main():
    conn = sqlite3.connect(DB_PATH)
    create_tables(conn)
    insert_data(conn)

    # 1. Run Factorial Block
    plsql_factorial(5)

    # 2. Display Initial Employees
    print_employees(conn, "Initial Employee Table:")

    # 3. Test Stored Procedure on EMP 101 (< 50000)
    plsql_increase_salary(conn, 101)

    # 4. Test Stored Procedure on EMP 103 (>= 50000)
    plsql_increase_salary(conn, 103)

    # 5. Display Updated Employees
    print_employees(conn, "Final Updated Employee Table:")

    conn.close()


if __name__ == "__main__":
    main()
