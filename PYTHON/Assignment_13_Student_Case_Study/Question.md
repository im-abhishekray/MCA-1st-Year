# Assignment 13: Case Study – Student Academic Records

## Official Problem Questions (from Python Lab Manual)

### Problem Statement
You are provided with a dataset containing student academic records. Each record includes:
- Student ID, Name, Gender, Subject scores (Math, Science, English, History), Overall attendance percentage.

1. Data Reading and Preprocessing:
   - Load the dataset using pandas.read_csv().
   - Display top 5 and bottom 5 records.
   - Handle missing data if any (e.g., missing subject scores or attendance).
2. Exploratory Data Analysis:
   - Calculate average score per subject.
   - Identify top 5 students with the highest total scores.
   - Group students by gender and show average marks using groupby().
3. Data Visualization:
   - Create the following plots:
     * Bar chart: Average marks per subject.
     * Box plot: Distribution of marks in each subject.
     * Histogram: Frequency distribution of attendance.
     * Line plot: Academic trend of one student across subjects.
   - Create a new column Result (Pass/Fail) based on total score criteria (e.g., >=40% in all subjects).
