# Enterprise E-Commerce Data Analysis System

Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite and Power BI.

A retail analytics project covering data cleaning, sales and product analysis, RFM segmentation, customer inactivity and cohort retention.

## Project structure

- `src/` — data loading, cleaning and analysis (10 modules)
- `sql/` — business queries
- `powerbi/` — report project and DAX measures
- `reports/` — results and recommendations

## Run the project

Place `OnlineRetail.csv` in `data/` (see [dataset instructions](data/README.md)). Run from the project folder:

```bash
python -m pip install -r requirements.txt
python main.py
python -m src._10_bi_export
python powerbi/build_report.py
```

Open `powerbi/RetailIntelligence.pbip` in Power BI Desktop and refresh. See [Power BI setup](powerbi/README.md).

## Results

| Metric | Value |
|---|---:|
| Retained sales revenue | 8,887,208.89 |
| Customers | 4,338 |
| Orders | 18,532 |
| Average order value | 479.56 |
| Repeat customer rate | 65.58% |
| 90-day inactivity rate | 33.61% |
| VIP customers | 902 |
| Month-one cohort retention | 23.65% |

Revenue excludes returns and invalid records. Inactivity is a churn proxy, not confirmed churn. December 2011 is incomplete. No comparable complete months exist for year-over-year growth.

Python and SQLite were tested against the supplied dataset. Power BI report definitions were checked offline; Desktop rendering and DAX still need to be tested.
