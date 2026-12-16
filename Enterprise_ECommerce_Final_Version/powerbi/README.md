# Power BI setup

1. Run `python -m src._10_bi_export` from the project root.
2. Run `python powerbi/build_report.py` to set your local CSV paths.
3. Open `RetailIntelligence.pbip` in Power BI Desktop and refresh. Enable PBIP/PBIR support if your Desktop version requires it.
4. Check the unfiltered cards against `reports/bi_results.md`.

Run step 2 again if you move the folder. Close Power BI first.

## Model

- Calendar[Date] 1:* Sales[Date]
- Customers[CustomerID] 1:* Sales[CustomerID]
- Cohorts is a separate aggregated table.

Sales pages use transaction filters. Customer metrics describe a fixed historical snapshot; cohort metrics exclude the final incomplete month. Change `INACTIVITY_DAYS` in `config.py` and export again to change the threshold.

## Report pages

- Executive overview: revenue, orders, customers and markets.
- Product and engagement: product sales, units and order timing.
- Customer segmentation: RFM, repeat purchasing and inactivity.
- Retention: cohort matrix and weighted retention by elapsed month.

If the project does not open, import the four generated CSV files in Desktop, set customer and invoice IDs to Text, dates to Date, create the relationships above, and add measures from `measures.dax`. Build the retention matrix with CohortMonth as rows, MonthIndex as columns and Retention Rate as values.

Power BI Desktop testing is pending. Do not publish cached reports or raw customer data.

Reference: https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview
