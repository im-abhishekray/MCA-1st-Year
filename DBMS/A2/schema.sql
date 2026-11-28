CREATE TABLE IF NOT EXISTS Match (
    Match_Id   INTEGER PRIMARY KEY,
    Team1      TEXT,
    Team2      TEXT,
    Ground     TEXT,
    Play_Date  TEXT,
    Winner     TEXT
);

CREATE TABLE IF NOT EXISTS Player (
    Player_Id  INTEGER PRIMARY KEY,
    Lname      TEXT,
    Fname      TEXT,
    Country    TEXT,
    Yborn      INTEGER,
    Bplace     TEXT,
    Ftest      INTEGER
);

CREATE TABLE IF NOT EXISTS Bowling (
    Match_Id   INTEGER,
    Player_Id  INTEGER,
    Novers     REAL,
    Maidens    INTEGER,
    Nrun_rcv   INTEGER,
    Nwickets   INTEGER,
    PRIMARY KEY (Match_Id, Player_Id),
    FOREIGN KEY (Match_Id) REFERENCES Match(Match_Id),
    FOREIGN KEY (Player_Id) REFERENCES Player(Player_Id)
);

CREATE TABLE IF NOT EXISTS Batting (
    Match_Id   INTEGER,
    Player_Id  INTEGER,
    Nrun_sc    INTEGER,
    PRIMARY KEY (Match_Id, Player_Id),
    FOREIGN KEY (Match_Id) REFERENCES Match(Match_Id),
    FOREIGN KEY (Player_Id) REFERENCES Player(Player_Id)
);
