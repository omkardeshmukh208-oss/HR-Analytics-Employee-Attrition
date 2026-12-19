
USE hr_analytics;

-- 1. Total Employees
SELECT COUNT(*) AS total_employees
FROM employees;

-- 2. Employee Attrition Count
SELECT Attrition, COUNT(*) AS employee_count
FROM employees
GROUP BY Attrition;

-- 3. Overall Attrition Rate
SELECT
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM employees;

-- 4. Attrition by Department
SELECT
    Department,
    COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY Department
ORDER BY employees_left DESC;

-- 5. Attrition by Gender
SELECT
    Gender,
    COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY Gender;

-- 6. Attrition by Overtime
SELECT
    OverTime,
    COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY OverTime;

-- 7. Average Monthly Income
SELECT
    Attrition,
    ROUND(AVG(MonthlyIncome), 2) AS average_income
FROM employees
GROUP BY Attrition;

-- 8. Attrition by Job Satisfaction
SELECT
    JobSatisfaction,
    COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;

-- 9. Attrition by Age Group
SELECT
    CASE
        WHEN Age < 25 THEN 'Under 25'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END AS age_group,
    COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY age_group
ORDER BY age_group;

-- 10. Attrition by Years at Company
SELECT
    YearsAtCompany,
    COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY YearsAtCompany
ORDER BY YearsAtCompany;
