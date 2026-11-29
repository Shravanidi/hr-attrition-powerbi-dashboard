# Build the dashboard in Power BI (step by step)

Time: about 3–4 hours. Needs Windows and **Power BI Desktop** (free from the Microsoft Store).
At the end you will have `HR_Attrition_Dashboard.pbix` and 2 screenshots to put in this repo.

Check numbers as you go: **1,470 employees, 237 left, attrition rate 16.1%.**

---

## Step 1: Load and clean the data in Power Query (45 min)

1. **Home → Get data → Text/CSV** → `data/raw/hr_employee_attrition.csv` → **Transform Data**.
2. Rename the query to `employees` (right panel → Name).
3. Remove useless columns: select `EmployeeCount`, `Over18`, `StandardHours` → right-click → **Remove Columns**. (Every row has the same value, so they carry no information.)
4. Replace codes with labels. Select `JobSatisfaction` → **Transform → Replace Values**: 1 → Low, 2 → Medium, 3 → High, 4 → Very High. Do the same for `EnvironmentSatisfaction`, `JobInvolvement`, `RelationshipSatisfaction`.
   - `Education`: 1 Below College, 2 College, 3 Bachelor, 4 Master, 5 Doctor
   - `WorkLifeBalance`: 1 Bad, 2 Good, 3 Better, 4 Best
   - `PerformanceRating`: 3 Excellent, 4 Outstanding
   - Faster way: **Add Column → Conditional Column**.
5. Add helper columns with **Add Column → Conditional Column**:
   - `AttritionFlag`: if `Attrition` = "Yes" then 1 else 0 → set type to Whole Number.
   - `AgeBand`: Age ≤ 25 → "18-25", ≤ 35 → "26-35", ≤ 45 → "36-45", else "46-60".
   - `IncomeBand`: MonthlyIncome < 3000 → "Under 3K", < 5000 → "3K-5K", < 8000 → "5K-8K", else "Over 8K".
   - `TenureBand`: YearsAtCompany ≤ 1 → "0-1 yrs", ≤ 3 → "2-3 yrs", ≤ 5 → "4-5 yrs", ≤ 10 → "6-10 yrs", else "10+ yrs".
6. Check data types (icon left of each column header): numbers as Whole Number, labels as Text.
7. **Home → Close & Apply**.

Short on time? Load `data/prepared/employees.csv` instead; it already has all these steps applied (made by `scripts/prepare_data.py`). But learn the Power Query steps before interviews.

## Step 2: Sort orders (10 min)

Bands sort alphabetically by default ("10+ yrs" before "2-3 yrs"). Fix: in Power Query add a number column, e.g. `TenureOrder` (1–5), then in **Data view** select `TenureBand` → **Column tools → Sort by column → TenureOrder**. Do the same for AgeBand and IncomeBand.

## Step 3: Measures (30 min)

1. **Home → Enter data** → name the table `_Measures` → Load.
2. Select `_Measures` → **New measure**, and paste each measure from [`powerbi/measures.dax`](../powerbi/measures.dax) one at a time.
3. Format: select `Attrition Rate` → **Measure tools → Format → Percentage**, 1 decimal.
4. Test each one in a Card visual before moving on.

## Step 4: Theme (5 min)

**View → Themes → Browse for themes** → `powerbi/hr_theme.json`.

## Step 5: Page 1, "Overview" (60 min)

Match the layout in `images/dashboard_preview.png`.

| Area | Visual | Fields |
|------|--------|--------|
| Top row | 5 **Cards** | Total Employees, Attrition Count, Attrition Rate, Avg Monthly Income, Avg Tenure (yrs) |
| Middle left | **Clustered bar chart** | Y-axis: JobRole · X-axis: Attrition Rate · sort by Attrition Rate descending |
| Middle right | 2 **Clustered column charts** | OverTime / MaritalStatus × Attrition Rate |
| Bottom | 3 **Clustered column charts** | TenureBand / IncomeBand / AgeBand × Attrition Rate |
| Left side | **Slicers** | Department, Gender |

For every chart:
- **Data labels: On.**
- **Bar colours from a rule:** Format → Bars → Colors → **fx** → Format style: *Field value* → `Attrition Bar Colour`.
- **Average line:** Analytics pane (magnifying glass icon) → Constant line → value **fx** → `Company Attrition Rate`.
- Give it a title that says the point: "Sales Representatives leave most (40%)".

## Step 6: Page 2, "Drivers" (45 min)

| Visual | Fields | What it shows |
|--------|--------|---------------|
| **Matrix** | Rows: JobLevel · Columns: OverTime · Values: Attrition Rate | Junior staff on overtime: about 53% leave |
| **Clustered bar** | WorkLifeBalance × Attrition Rate | "Bad" work-life balance: 31% leave |
| **Clustered bar** | BusinessTravel × Attrition Rate | Frequent travellers: 25% |
| **Clustered column** | StockOptionLevel × Attrition Rate | No stock options: 24% |
| **Cards** | Overtime Risk Multiple, Income Gap %, Early Leaver Share | 2.9x, 30%, 43% |
| **Table** | Department, Total Employees, Attrition Count, Attrition Rate | Department summary |

Matrix tip: **Format → Cell elements → Background color → On**, for a heat map.

## Step 7: Finish (20 min)

1. Add a **text box** on each page with 3 key findings.
2. **View → Sync slicers** so Department filters both pages.
3. Save as `powerbi/HR_Attrition_Dashboard.pbix`.
4. Screenshot both pages (**Win + Shift + S**) → save as `images/page1_overview.png` and `images/page2_drivers.png`.
5. In the README, replace `images/dashboard_preview.png` with your two screenshots.
6. Optional: **File → Export → PDF**, and save as `powerbi/HR_Attrition_Dashboard.pdf`, so people without Power BI can see it.
7. Commit and push.

## Practice questions (try to answer with the dashboard)

1. Which department has the highest attrition among people with "Low" job satisfaction?
2. Does attrition differ between men and women once you filter to Sales only?
3. Among Laboratory Technicians, does overtime still matter?
4. Make a scatter chart of TotalWorkingYears vs MonthlyIncome coloured by Attrition. What do you see?
5. Add a **drill-through** page: right-click a JobRole → see its employees' details.
