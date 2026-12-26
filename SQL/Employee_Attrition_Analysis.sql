/*
Purpose: Summarize employee attrition and average monthly income
         by Department and Job Role.
Model tables: Fact_Employee, Dim_Department, Dim_Job_Role
*/

SELECT
    d.Department,
    j.JobRole,
    COUNT(CASE WHEN f.Attrition = 'Yes' THEN 1 END) AS AttritionCount,
    ROUND(AVG(CAST(f.MonthlyIncome AS DECIMAL(18, 2))), 2) AS AverageMonthlyIncome
FROM Fact_Employee AS f
INNER JOIN Dim_Department AS d
    ON f.DepartmentKey = d.DepartmentKey
INNER JOIN Dim_Job_Role AS j
    ON f.JobRoleKey = j.JobRoleKey
GROUP BY d.Department, j.JobRole
ORDER BY AttritionCount DESC;
