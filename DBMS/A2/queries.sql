-- 1. (a)
SELECT DISTINCT M.Ground
FROM Match M
JOIN Batting B ON M.Match_Id = B.Match_Id
JOIN Player P  ON B.Player_Id = P.Player_Id
WHERE P.Fname LIKE 'S%';

-- 1. (b)
SELECT B.Player_Id
FROM Bowling B
WHERE B.Match_Id = 2576
  AND NOT EXISTS (
      SELECT 1
      FROM Batting BT
      WHERE BT.Match_Id = B.Match_Id
        AND BT.Player_Id = B.Player_Id
  );

-- 1. (c)
SELECT P.Player_Id,
       P.Fname,
       P.Lname,
       ROUND(AVG(B.Nrun_sc), 2) AS Batting_Average
FROM Player P
JOIN Batting B ON P.Player_Id = B.Player_Id
WHERE P.Country = 'India'
GROUP BY P.Player_Id, P.Fname, P.Lname;

-- 1. (d)
SELECT P.Fname,
       P.Lname,
       B.Novers,
       M.Ground
FROM Player P
JOIN Bowling B ON P.Player_Id = B.Player_Id
JOIN Match M   ON B.Match_Id = M.Match_Id
WHERE B.Novers = (
    SELECT MAX(Novers)
    FROM Bowling
);

-- 2. (a)
SELECT P.Player_Id,
       P.Fname,
       P.Lname,
       SUM(B.Nrun_sc) AS Total_Runs
FROM Player P
JOIN Batting B ON P.Player_Id = B.Player_Id
WHERE P.Ftest = 1991
GROUP BY P.Player_Id, P.Fname, P.Lname;

-- 2. (b)
SELECT P.Player_Id,
       P.Fname,
       P.Lname,
       P.Yborn,
       COALESCE(SUM(B.Nwickets), 0) AS Total_Wickets
FROM Player P
LEFT JOIN Bowling B ON P.Player_Id = B.Player_Id
WHERE P.Yborn = (
    SELECT MAX(Yborn)
    FROM Player
)
GROUP BY P.Player_Id, P.Fname, P.Lname, P.Yborn;

-- 2. (c)
SELECT P.Player_Id,
       P.Fname,
       P.Lname
FROM Player P
JOIN Batting B ON P.Player_Id = B.Player_Id
GROUP BY P.Player_Id, P.Fname, P.Lname
HAVING COUNT(DISTINCT B.Match_Id) = 1;

-- 2. (d)
SELECT P.Player_Id,
       P.Fname,
       P.Lname,
       B.Nwickets,
       M.Ground
FROM Player P
JOIN Bowling B ON P.Player_Id = B.Player_Id
JOIN Match M   ON B.Match_Id = M.Match_Id
WHERE B.Nwickets = (
    SELECT MAX(Nwickets)
    FROM Bowling
);

-- 3. (a)
SELECT M.Ground,
       B.Nrun_sc AS Highest_Runs
FROM Batting B
JOIN Player P ON B.Player_Id = P.Player_Id
JOIN Match M  ON B.Match_Id = M.Match_Id
WHERE P.Fname = 'Sachin' AND P.Lname = 'Tendulkar'
ORDER BY B.Nrun_sc DESC
LIMIT 1;

-- 3. (b)
SELECT DISTINCT P.Fname,
       P.Lname
FROM Player P
JOIN Bowling B ON P.Player_Id = B.Player_Id
WHERE P.Country = 'Srilanka'
  AND B.Maidens >= 2;

-- 3. (c)
SELECT P.Fname,
       P.Lname,
       COALESCE(SUM(B.Nwickets), 0) AS Total_Wickets
FROM Player P
LEFT JOIN Bowling B ON P.Player_Id = B.Player_Id
WHERE P.Bplace = 'Mattumagala'
GROUP BY P.Player_Id, P.Fname, P.Lname;

-- 3. (d)
SELECT P.Player_Id,
       P.Fname,
       P.Lname
FROM Player P
JOIN (
    SELECT Player_Id, Match_Id FROM Batting
    UNION
    SELECT Player_Id, Match_Id FROM Bowling
) T ON P.Player_Id = T.Player_Id
GROUP BY P.Player_Id, P.Fname, P.Lname
HAVING COUNT(DISTINCT T.Match_Id) > 1;
