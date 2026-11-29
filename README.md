# HR Attrition Analysis Dashboard (Power BI)

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-1F3A5F) ![Power Query](https://img.shields.io/badge/Power%20Query-555) ![Data](https://img.shields.io/badge/IBM%20HR%20data-1%2C470%20employees-informational)

An interactive Power BI dashboard that explains why employees leave, built on the IBM HR Analytics dataset (1,470 employees, 35 attributes). Covers data preparation in Power Query, DAX measures, and a 2-page report with findings for HR.

![Dashboard overview](images/dashboard_preview.png)

**Contents:** [Business question](#business-question) · [Key findings](#key-findings) · [Recommendations for HR](#recommendations-for-hr) · [Analysis notebook](#analysis-notebook) · [Dashboard pages](#dashboard-pages) · [DAX measures](#dax-measures) · [Data preparation (Power Query)](#data-preparation-power-query) · [Dataset](#dataset) · [Repository structure](#repository-structure) · [Skills shown](#skills-shown) · [Author](#author)

## Business question

The company loses **16.1%** of its staff (237 of 1,470). HR wants to know **who leaves, why, and where to act first.**

## Key findings

| # | Finding | Number |
|---|---------|--------|
| 1 | **Overtime is the biggest driver** | 30.5% of employees on overtime leave, against 10.4%: **2.9x** |
| 2 | **Junior + overtime is a crisis** | Job Level 1 employees on overtime: **53%** leave |
| 3 | **New joiners leave fastest** | 35% attrition in the first year; **43%** of all leavers left within 2 years |
| 4 | **Low pay pushes people out** | Under 3K monthly income: 29% attrition. Leavers earn **30%** less on average than stayers |
| 5 | **Sales Representatives** | 40% attrition, the highest of any role; Research Directors 2.5% |
| 6 | **Young and single** | 18–25 year olds: 36%; single employees: 26% (married: 12%) |
| 7 | **Stock options help retention** | No stock options: 24% attrition; level 1–2: 8–9% |

## Recommendations for HR

1. **Cap and track overtime**, starting with Job Level 1 and Sales roles.
2. **Fix the first year:** structured onboarding, a buddy, and 3- and 6-month check-ins.
3. **Review entry-level pay** for roles below 3K, especially Sales Representatives and Lab Technicians.
4. **Extend stock options** (level 1) to high performers at junior levels.
5. **Watch frequent travellers** (25% attrition) and people rating work-life balance "Bad" (31%).

## Analysis notebook

[`notebooks/hr_attrition_eda.ipynb`](notebooks/hr_attrition_eda.ipynb) holds the analysis behind the dashboard, and every chart renders on GitHub: attrition by 7 factors, a job level × overtime heat map, the income gap (boxplot), and the correlation of each numeric factor with leaving.

## Dashboard pages

| Page | Contents |
|------|----------|
| 1. Overview | KPI cards; attrition rate by job role, overtime, marital status, tenure, income and age; Department and Gender slicers |
| 2. Drivers | Job level × overtime heat map; work-life balance; business travel; stock options; risk cards (overtime multiple, income gap, early leavers) |

Bars turn **red** when a group's attrition is 1.3x the company average or more (a DAX colour measure), and every chart shows the company average as a reference line.

## DAX measures

All measures are in [`powerbi/measures.dax`](powerbi/measures.dax). Examples:

```dax
Attrition Rate = DIVIDE ( [Attrition Count], [Total Employees], 0 )

Company Attrition Rate = CALCULATE ( [Attrition Rate], REMOVEFILTERS ( employees ) )

Attrition Bar Colour =
IF ( [Attrition Rate] >= 1.3 * [Company Attrition Rate], "#C0392B", "#B8C4D0" )

Overtime Risk Multiple =
DIVIDE ( [Attrition Rate (Overtime)], [Attrition Rate (No Overtime)] )
```

## Data preparation (Power Query)

- Removed 3 columns with one constant value (`EmployeeCount`, `Over18`, `StandardHours`).
- Replaced rating codes (1–4, 1–5) with labels (Low … Very High, Below College … Doctor).
- Added `AttritionFlag` (1/0) and band columns for Age, Income and Tenure, with custom sort order.
- No missing values or duplicates in the source (checked).

`scripts/prepare_data.py` applies the same steps in Python, to cross-check the Power Query output.

## Dataset

[IBM HR Analytics Employee Attrition & Performance](https://github.com/IBM/employee-attrition-aif360): a sample dataset created by IBM data scientists, published under the Apache 2.0 licence. 1,470 rows, 35 columns. Income values are as given in the source, with no currency stated.

## Repository structure

```
hr-attrition-powerbi-dashboard/
├── data/
│   ├── raw/hr_employee_attrition.csv
│   └── prepared/employees.csv
├── powerbi/
│   ├── measures.dax              # every DAX measure
│   ├── hr_theme.json             # report theme
│   └── HR_Attrition_Dashboard.pbix   (added after building)
├── docs/
│   ├── POWER_BI_BUILD_GUIDE.md   # page-by-page build steps
│   └── INTERVIEW_QA.md
├── images/
├── notebooks/hr_attrition_eda.ipynb
├── scripts/prepare_data.py
└── README.md
```

## Skills shown

Power BI Desktop · Power Query (cleaning, conditional columns, data types) · DAX (`CALCULATE`, `DIVIDE`, `REMOVEFILTERS`, conditional formatting measures) · report design · slicers and sync · HR analytics · turning data into recommendations

## Author

**Shravani Darvekar** · B.Tech [Branch], [College] · [LinkedIn URL] · [Email]
