# Interview practice: HR Attrition Power BI project

## 1. The 2-minute project pitch

> "I built a two-page Power BI dashboard on IBM's HR attrition dataset of 1,470 employees, to find out who leaves and why. I cleaned the data in Power Query, replacing rating codes with labels and adding age, income and tenure bands, and wrote DAX measures for attrition rate, a company-average reference line, and a colour rule that turns high-risk groups red.
>
> The clearest driver was overtime: people working overtime leave at 31%, about three times the rate of others, and junior employees on overtime leave at 53%. New joiners are also at risk: 43% of leavers left within two years. So I recommended capping overtime for junior staff, strengthening onboarding in the first year, and reviewing entry-level pay."

## 2. About the project

**Q: Why this dataset?**
It's a well-known public HR dataset from IBM, with a clear business question. Attrition is expensive for companies, so it's a realistic problem to solve.

**Q: Which finding would you act on first, and why?**
Overtime for junior staff, because it has the biggest effect (53% attrition) and HR can control it directly, unlike age or marital status.

**Q: Does overtime *cause* attrition?**
Not proven. The data shows a strong link, but people planning to leave might also be in stressed teams. I'd recommend a pilot: cap overtime in one department and compare.

**Q: What would you improve?**
Add a drill-through page per employee group, a what-if parameter for overtime reduction, and a simple prediction model in Python to score each employee's risk.

## 3. Power BI questions

**Q: Calculated column vs measure?**
A calculated column is computed once per row and stored (like `AgeBand`). A measure is computed at query time for whatever filters apply (like `Attrition Rate`). Use measures for aggregations.

**Q: What does CALCULATE do?**
It evaluates an expression under changed filters. `CALCULATE([Attrition Rate], employees[OverTime] = "Yes")` gives the rate for overtime workers only.

**Q: Why DIVIDE instead of `/`?**
DIVIDE handles division by zero safely and returns a blank or an alternative value, instead of an error.

**Q: What does REMOVEFILTERS (or ALL) do?**
Removes filters so you get the overall value. I used it to show the company average next to each group.

**Q: What is Power Query?**
The data preparation tool inside Power BI. Every step (remove columns, replace values, add columns) is recorded and replays automatically on refresh.

**Q: What is filter context?**
The set of filters applied to a calculation, coming from slicers, visual axes and rows. The same measure shows different values in each bar because each bar has a different filter context.

**Q: Star schema?**
A design with one fact table (events, like sales) surrounded by dimension tables (descriptions, like product or date). This project is a single table because the source is one row per employee; in a bigger model I'd split out dimensions.

**Q: How do you share a Power BI report?**
Publish to the Power BI Service, then share or embed it. For people without Power BI, export to PDF.

**Q: What visual for what purpose?**
Bar or column charts to compare categories, line charts for trends over time, cards for single KPIs, a matrix for two categories at once, and a scatter chart for the relationship between two numbers.

## 4. HR analytics questions

**Q: How is attrition rate calculated?**
Leavers ÷ total employees in the period. Here: 237 ÷ 1,470 = 16.1%.

**Q: Why does a high attrition rate matter?**
Replacing an employee costs hiring, training and lost productivity, often months of salary. It also hurts team morale.
