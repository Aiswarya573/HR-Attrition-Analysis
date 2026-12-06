
-- ==========================================
-- HR ATTRITION ANALYSIS PROJECT
-- SQL QUERIES
-- ==========================================

-- 1. Select Database
USE hr_analytics;

-- 2. View Total Records
SELECT COUNT(*)
FROM hr_analytics_final;

-- 3. View First 10 Records
SELECT *
FROM hr_analytics_final
LIMIT 10;

-- 4. Attrition Count
SELECT Attrition, COUNT(*) AS Employee_Count
FROM hr_analytics_final
GROUP BY Attrition;

-- 5. Department-wise Employee Count
SELECT Department, COUNT(*) AS Total_Employees
FROM hr_analytics_final
GROUP BY Department;

-- 6. Attrition Rate
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes'
        THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes'
        THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM hr_analytics_final;

-- 7. Department-wise Attrition
SELECT
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes'
        THEN 1 ELSE 0 END) AS Employees_Left
FROM hr_analytics_final
GROUP BY Department
 
 --8. Join Concept(Inner Join)

 SELECT
    e.EmployeeNumber,
    e.Department,
    d.DepartmentID
FROM employees e
INNER JOIN departments d
ON e.Department = d.DepartmentName;

--9. Join Concept(Left Join)
SELECT
    e.EmployeeNumber,
    e.Department,
    d.DepartmentName
FROM employees e
LEFT JOIN departments d
ON e.Department = d.DepartmentName;

--10. Join Concept(Right Join)
SELECT
    e.EmployeeNumber,
    e.Department,
    d.DepartmentName
FROM employees e
RIGHT JOIN departments d
ON e.Department = d.DepartmentName;

--11. Subquery Concept
SELECT
    EmployeeNumber,
    Department,
    MonthlyIncome
FROM employees
WHERE MonthlyIncome > (
    SELECT AVG(MonthlyIncome)
    FROM employees
);

--12. Case-When Concept
SELECT
    EmployeeNumber,
    MonthlyIncome,
    CASE
        WHEN MonthlyIncome < 3000 THEN 'Low Salary'
        WHEN MonthlyIncome < 7000 THEN 'Medium Salary'
        ELSE 'High Salary'
    END AS Salary_Category
FROM employees;

--13. Case-When with Group By Concept
SELECT
    CASE
        WHEN MonthlyIncome < 3000 THEN 'Low Salary'
        WHEN MonthlyIncome < 7000 THEN 'Medium Salary'
        ELSE 'High Salary'
    END AS Salary_Category,
    COUNT(*) AS Total_Employees
FROM employees
GROUP BY Salary_Category;

--14. CTE Concept
WITH Department_Analysis AS (
    SELECT
        Department,
        COUNT(*) AS Total_Employees,
        SUM(
            CASE
                WHEN Attrition = 'Yes' THEN 1
                ELSE 0
            END
        ) AS Employees_Left
    FROM employees
    GROUP BY Department
)

SELECT
    Department,
    Total_Employees,
    Employees_Left,
    ROUND(
        Employees_Left * 100.0 / Total_Employees, 2
    ) AS Attrition_Rate
FROM Department_Analysis
ORDER BY Attrition_Rate DESC;

--15. Window Function Concept
WITH Department_Attrition AS (
    SELECT
        Department,
        SUM(
            CASE
                WHEN Attrition = 'Yes' THEN 1
                ELSE 0
            END
        ) AS Employees_Left
    FROM employees
    GROUP BY Department
)

SELECT
    Department,
    Employees_Left,
    RANK() OVER (
        ORDER BY Employees_Left DESC
    ) AS Attrition_Rank
FROM Department_Attrition;
