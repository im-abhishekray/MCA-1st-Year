# Assignment 2: Cricket Tournament Database

## Official Question & Schema (from DBMS.pdf)

ASSIGNMENT NO. 2 
Database for Cricket Tournament. 
………………………………………………………………………… 
Aim: Relational query language provides a powerful and flexible way to interact 
with relational databases, enabling efficient data management and retrieval. 
 
1. Create a user with your name, and then solve the following problem under the user. 
(a) Match 
 M atch_Id Team1 Team2 Ground Play_Date Winner 
 
(b) Player 
P l a ye r _Id Lname Fname Country Yborn Bplace Ftest 
 
(c) Bowling 
Match_Id Player_Id Novers Maidens Nrun_rcv Nwickets 
 
(d) Batting 
Match_Id Player_Id Nrun_sc 
 
2. Add the following constraints 
 BOWLING(Match_Id) references MATCH(Match_Id) 
 BOWLING (Player_Id) references PLAYER(Player_Id) 
 BATTING(Match_Id) references MATCH(Match_Id) 
 BATTING (Player_Id) references PLAYER(Player_Id) 
 
3. Insert the following 
(a) Data for Match table  
 
Match_Id Team1 Team2 Ground Play_Date Winner 
2475 Austrilia India Melbourn 10-FEB-08 Team2 
2576 India Srilanka Adeliaide 19-FEB-08 Team1 
2677 Austrilia India Sydney 02-MAR-08 Team1 
2778 Austrilia Srilanka Brisbane 04-MAR-08 Team2 
2879 Srilanka India Colombo 27-AUG-08 Team2 
 
(b) Data for Player table  
Player_Id Lname Fname Country Yborn Bplace Ftest 
49001 Tendulkar Sachin India 1973 Mumbai 1986 
49002 Dravid Rahul India 1973 Indore 1996 
59001 Vass Chaminda Srilanka 1974 Mattumagala 1994 
 
 
 
            5               Name of the Faculty: MR. PRANABESH SENGUPTA 
                              Designation and Department: ASSISTANT PROFESSOR & CSS  
                              Brainware University, Kolkata 
  
 
59002 Jayasuriya Sanath Srilanka 1969 Matara 1991 
69001 Lee Brett Austrilia 1976 Wollongong 1999 
69002 Symonds Andrew Austrilia 1975 Birminghum 2004 
 
(c) Data for Bowling table 
Match_Id Player_Id Novers Maidens Nrun_rcv Nwickets 
2576 59001 8 3 58 1 
2677 69001 10 1 27 3 
2879 49002 7 0 44 0 
2576 49001 3 2 15 1 
2778 59001 7 1 20 5 
 
(d) Data for Batting table 
Match_Id Player_Id Nrun_sc 
2677 49001 60 
2778 59002 71 
2879 59001 60 
2778 69002 17 
2879 59002 45 
2576 49001 36 
2475 49002 72 
 
1.  
a) Find the ground of the matches batted by player whose Fname is starting from ‘S’. 
b) Find Id’s of player that have bowled in the match 2576 but not have batted. 
c) Find the batting average of each Indian player along with the Player_Id 
d) Find the name of that player who has bowled highest number of overs and also find the 
ground where he has bowled. 
 
2.  
a) Find the total run scored by a player who played First Test in 1991. 
b) Find the name and the number of wickets taken by the youngest player in the data base. 
c) Find the names of the players who batted in only one match. 
d) Find the name of the player who has taken the highest wickets in a particular match andalso 
find the ground where the player has taken the wickets. 
3.  
a) Find the ground where Sachin Tendulkar has scored his highest run. 
b) Find out the name of a Srilankan bowler who has delivered at least 2 maiden overs. 
c) Find the Number of wickets of that player whose Birth place in Mattumagala. 
d) Find the names of the players who played in more than one matches.
