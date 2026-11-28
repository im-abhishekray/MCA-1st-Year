# Assignment 14: Case Study – COVID-19 Impact Analysis

## Official Problem Questions (from Python Lab Manual)

### Problem Statement
You are working as a data analyst to study the impact of COVID-19 across Indian states. The dataset contains:
- State, Date, Confirmed cases, Recovered cases, Deaths, Active cases.

1. Load and Understand the Data:
   - Read the dataset from a .csv file using pd.read_csv().
   - Parse the Date column as a datetime object.
2. Data Cleaning:
   - Handle missing or inconsistent entries.
   - Remove duplicates and check for data types.
3. Time Series and Aggregation:
   - Show total confirmed, recovered, and deaths state-wise.
   - Use groupby() on State to find:
     * Highest and lowest impacted states.
     * Daily trends in confirmed cases.
4. Visualization:
   - Line plot: Total confirmed cases trend over time for top 3 states.
   - Bar chart: State-wise total recovered cases.
   - Pie chart: Proportion of deaths across top 5 states.
   - Scatter plot: Daily new cases vs daily recovered.
