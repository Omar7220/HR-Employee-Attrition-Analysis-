# HR Employee Attrition Analysis

**End-to-end HR analytics project using Power BI, SQL, and Python to explore employee attrition, uncover workforce patterns, and translate findings into practical retention actions.**

> This repository contains a portfolio case study built around the IBM HR Analytics Employee Attrition & Performance dataset. The risk categories are a transparent, rule-based prioritization aid—not a validated predictive model or a substitute for HR judgment.

## Power BI dashboard

The interactive report is organized into four pages, moving from workforce performance to attrition drivers, unusual patterns, and employee-level risk review.

### 1. HR Employee Attrition

![HR Employee Attrition dashboard](Screenshots/HR%20employee%20Atrrition%20-%20Copy.png)

A workforce overview with headline employee and attrition measures, department and job-role comparisons, and demographic analysis. It helps HR leaders understand where turnover is concentrated.

### 2. Why Employees Leave

![Why Employees Leave dashboard](Screenshots/Why%20employee%20leave.png)

Explores relationships between attrition and overtime, job satisfaction, work-life balance, business travel, compensation, and tenure. These are observed associations in the dataset and should not be interpreted as proof of causation.

### 3. Outlier Analysis

![Outlier Analysis dashboard](Screenshots/Outlier%20Analysis%20-%20Copy.png)

Highlights employee segments that warrant closer investigation, including high-salary exits by tenure, long periods without promotion, distance-from-home patterns, and compensation differences by education field.

### 4. Employees at Risk

![Employees at Risk dashboard](Screenshots/Employee%20at%20risk.png)

Uses a rule-based score built from five workforce signals to group records into Very High, High, Medium, and Low risk categories. The dashboard shows 33 Very High, 132 High, 337 Medium, and 385 Low risk records in the displayed risk segment. These counts should not be presented as covering all 1,470 employees without confirming the report's filter context.

## Business questions

- What is the overall attrition level, and how does it vary by department, job role, age, and gender?
- Which workplace and engagement indicators are associated with higher attrition?
- Are there unusual patterns in tenure, compensation, promotion history, or commute distance?
- Which employee records should HR review first under the dashboard's transparent risk rules?
- How can HR focus retention conversations and workforce planning where the data indicates greater exposure?

## Selected findings

- The dataset contains 1,470 employee records, with 237 recorded exits and an overall attrition rate of 16.12% in the unfiltered workforce overview.
- Sales Representatives and Laboratory Technicians show the highest job-role attrition rates in the presentation (39.8% and 23.9%, respectively); Sales has the highest department rate (20.6%).
- Attrition is 30.5% among employees recorded as working overtime versus 10.4% among those not working overtime.
- Employees aged 18–25 show an attrition rate of approximately 35.8% in the presentation.
- Distance from home shows a comparatively narrow range of attrition rates in the displayed analysis; it is not a strong standalone signal in this dataset.
- The rule-based risk view highlights a subset of employee records for prioritization. The score is intended to support review and conversations, not to label individuals or make automated employment decisions.

All findings are descriptive and depend on the report's filters and definitions. Correlation does not establish causation, and results should be validated with current organizational data before operational use.

## Data model — Star Schema

The Power BI model uses the following table names, as confirmed for the database:

```mermaid
erDiagram
    Dim_Department ||--o{ Fact_Employee : DepartmentKey
    Dim_Job_Role ||--o{ Fact_Employee : JobRoleKey
    Dim_Education_Field ||--o{ Fact_Employee : EducationFieldKey
    Fact_Employee {
        int EmployeeNumber
        int DepartmentKey
        int JobRoleKey
        int EducationFieldKey
        string Attrition
        decimal MonthlyIncome
    }
    Dim_Department {
        int DepartmentKey
        string Department
    }
    Dim_Job_Role {
        int JobRoleKey
        string JobRole
    }
    Dim_Education_Field {
        int EducationFieldKey
        string EducationField
    }
```

`Fact_Employee` is the central employee-level fact table. The three dimensions provide descriptive attributes for filtering and grouping. The relationship key names shown above should be checked against the final PBIX model before reusing the SQL in another database.

## Power BI report

The complete Power BI Desktop report is included in the repository:

[**Open / download the Power BI file**](PowerBI/HR%20Employee%20Attrition%20Dashboard.pbix)

The report is designed around reusable measures for workforce size, active employees, employee exits, attrition rate, average monthly income, and the employee risk score. DAX variables are used to make calculation logic easier to read and maintain. Open the PBIX in Power BI Desktop to inspect the model, measures, relationships, filters, and report interactions.

## SQL analysis

The SQL task joins the employee fact table to Department and Job Role dimensions, calculates attrition count and average monthly income for each department/job-role combination, and sorts by attrition count descending.

See [SQL/Employee_Attrition_Analysis.sql](SQL/Employee_Attrition_Analysis.sql).

## Python analysis

The Python task classifies employees by `TotalWorkingYears`:

| Experience level | Rule |
|---|---:|
| Junior | Less than 5 years |
| Mid | 5–9 years |
| Senior | 10 years or more |

It then prints a summary with `ExperienceLevel` and `EmployeeCount`. The script accepts a local Excel path through `--input` rather than relying on a machine-specific path.

See [Python/Employee_Experience_Classification.py](Python/Employee_Experience_Classification.py).

## Stakeholder presentation

The accompanying presentation summarizes the business context, key findings, outlier analysis, risk segmentation, and recommended HR actions.

[**Open / download the stakeholder presentation**](Presentation/HR_Employee_Attrition_Analysis.pptx)

## Recommendations for HR stakeholders

1. Review overtime levels and workload distribution in roles with higher observed attrition.
2. Conduct targeted stay interviews and manager check-ins in Sales and Laboratory Technician teams.
3. Review engagement, satisfaction, and work-life balance signals with employees and managers.
4. Benchmark compensation for relevant roles and tenure bands before making pay decisions.
5. Make career paths and promotion criteria more transparent, and review long promotion gaps in context.
6. Use the risk categories as a conversation queue for human review—not as an automated decision rule.

## Tools and technologies

- **Power BI:** data modeling, star schema, DAX measures, interactive report pages
- **SQL:** relational joins, grouped aggregations, conditional counts, sorting
- **Python:** pandas, Excel ingestion, experience classification, grouped summaries
- **Presentation:** stakeholder narrative, interpretation, and recommendations

## Repository structure

```text
HR-Employee-Attrition-Analysis-/
├── README.md
├── PowerBI/
│   └── HR Employee Attrition Dashboard.pbix
├── Presentation/
│   └── HR_Employee_Attrition_Analysis.pptx
├── SQL/
│   └── Employee_Attrition_Analysis.sql
├── Python/
│   └── Employee_Experience_Classification.py
├── Dataset/
│   └── README.md
└── Screenshots/
    ├── HR employee Atrrition - Copy.png
    ├── Why employee leave.png
    ├── Outlier Analysis - Copy.png
    └── Employee at risk.png
```

## Dataset and privacy

The project presentation identifies the source as the IBM HR Analytics Employee Attrition & Performance dataset (1,470 rows and 35 attributes). The dataset itself is not included here. See [Dataset/README.md](Dataset/README.md) for setup notes. Do not publish confidential employee data or personally identifiable information.

## Notes and limitations

- Attrition patterns are descriptive and do not establish causation.
- The risk score is rule-based and should be reviewed for fairness, relevance, and business validity before use.
- Risk-category counts are shown for the dashboard's displayed risk segment; confirm filters and population scope before comparing them with total headcount.
- The PBIX should be opened in Power BI Desktop to inspect relationships, DAX definitions, and refresh configuration.
