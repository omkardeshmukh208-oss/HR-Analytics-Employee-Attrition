# HR Analytics & Employee Attrition Analysis

## Project Overview

This project analyzes employee data to understand workforce patterns and identify factors associated with employee attrition. It uses Python, MySQL, SQL, and Power BI to perform data cleaning, exploratory data analysis, database querying, and interactive dashboard development.

## Objectives

- Analyze overall employee attrition.
- Identify attrition patterns across departments and gender.
- Understand the relationship between overtime and attrition.
- Analyze attrition across job satisfaction and age groups.
- Present key HR metrics through an interactive Power BI dashboard.

## Technologies Used

- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **Database:** MySQL
- **Query Language:** SQL
- **Visualization:** Power BI
- **Tools:** VS Code, MySQL Workbench, Git, GitHub

## Dataset

- Source: [IBM HR Analytics Employee Attrition Dataset – Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- Original records: 1,470 employees
- Original columns: 35
- Cleaned columns: 32
- Missing values: 0
- Duplicate records: 0

## Project Workflow

1. **Data Exploration:** Examined dataset structure, data types, missing values, and duplicates.
2. **Data Cleaning:** Removed unnecessary columns and checked employee ID uniqueness.
3. **Exploratory Data Analysis:** Analyzed attrition by department, gender, overtime, income, age, and job satisfaction.
4. **Data Visualization:** Created five charts using Python.
5. **MySQL Integration:** Imported 1,470 cleaned employee records into MySQL.
6. **SQL Analysis:** Developed SQL queries to analyze employee attrition.
7. **Power BI Dashboard:** Created KPI cards and interactive visualizations.

## Key Findings

- Total employees: **1,470**
- Employees who left: **237**
- Employees who stayed: **1,233**
- Overall attrition rate: **16.12%**
- Average monthly income: **6,503.93**

### Additional Insights

- Research & Development recorded the highest number of employees leaving (133).
- Male employees accounted for 150 departures, compared with 87 female employees.
- Employees working overtime accounted for 127 departures.
- Job satisfaction level 3 recorded 73 departures.

*These are employee departure counts, not department- or group-specific attrition rates.*

## Power BI Dashboard

![HR Analytics Dashboard](images/dashboard.png)

## Python Visualizations

The project includes five visualizations:

- Attrition by Department
- Attrition by Gender
- Attrition by Overtime
- Attrition by Monthly Income
- Attrition by Job Satisfaction

## Project Structure

```text
HR-Analytics-Employee-Attrition/
│
├── dataset/
│   ├── WA_Fn-UseC_-HR-Employee-Attrition.csv
│   └── cleaned_hr_employee_attrition.csv
│
├── images/
│   ├── dashboard.png
│   ├── attrition_by_department.png
│   ├── attrition_by_gender.png
│   ├── attrition_by_overtime.png
│   ├── attrition_by_income.png
│   └── attrition_by_job_satisfaction.png
│
├── powerbi/
│   └── HR_Analytics_Dashboard.pbix
│
├── python/
│   ├── data_exploration.py
│   ├── data_cleaning.py
│   ├── eda_analysis.py
│   ├── visualizations.py
│   └── load_to_mysql.py
│
├── sql/
│   └── hr_analysis.sql
│
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run the Project

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the data exploration and cleaning scripts.
5. Configure your local MySQL credentials in a `.env` file.
6. Create the `hr_analytics` database in MySQL.
7. Run the MySQL import script:

```bash
python python/load_to_mysql.py
```

8. Execute the SQL queries in MySQL Workbench.
9. Open the Power BI dashboard from the `powerbi` folder.

## Conclusion

This project demonstrates an end-to-end HR data analytics workflow, from raw dataset exploration and cleaning to SQL analysis and Power BI dashboard development. It provides insights into employee attrition patterns and workforce characteristics.

## Author

**Omkar Anant Deshmukh**

- GitHub: [omkardeshmukh208-oss](https://github.com/omkardeshmukh208-oss)
- - LinkedIn: [Omkar Deshmukh](https://www.linkedin.com/in/omkar-deshmukh-b4381131b)
- Email: omkardeshmukh208@gmail.com