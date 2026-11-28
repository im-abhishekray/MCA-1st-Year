CREATE TABLE IF NOT EXISTS DEPARTMENT (
    Dept_id    INTEGER PRIMARY KEY,
    Dept_name  TEXT,
    Dept_loc   TEXT
);

CREATE TABLE IF NOT EXISTS STUD_MEMBER (
    Roll_no     TEXT PRIMARY KEY,
    Name        TEXT NOT NULL,
    Dept_id     INTEGER,
    Semester    INTEGER,
    Contact_no  TEXT,
    Gender      TEXT NOT NULL,
    FOREIGN KEY (Dept_id) REFERENCES DEPARTMENT(Dept_id)
);
