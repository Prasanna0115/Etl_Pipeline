# E-commerce ETL Pipeline

A beginner-friendly Python project that extracts e-commerce order data from a
CSV file, cleans and validates it, then creates sales summaries, charts, and
run logs.

## Project Overview

The pipeline uses a raw CSV file as its input. It cleans the order data, saves
a cleaned CSV, analyzes sales, writes a text report, and saves four charts.
The input and output paths are built with `pathlib`, so the pipeline can be
run from the project folder without hard-coding a computer-specific path.

On the supplied data, the raw file contains 508 rows and 15 columns. The
cleaned file currently contains 493 rows and 15 columns.

## Project Objectives

- Practice the Extract, Transform, Load (ETL) workflow.
- Clean and validate tabular data with pandas.
- Organize loading and cleaning code in a separate Python module.
- Create clear sales summaries and Matplotlib visualizations.
- Record pipeline activity in timestamped log files.

## Technologies Used

- Python
- pandas
- Matplotlib
- Python standard library: `pathlib`, `logging`, and `datetime`

## Project Structure

```text
ETL_Pipeline/
├── Data/
│   ├── ecommerce_orders_raw_dirty.csv
│   └── ecommerce_orders_clean.csv
├── Visualizations/
│   ├── monthly_sales_trend.png
│   ├── top_5_products_by_sales.png
│   ├── sales_by_order_status.png
│   └── sales_by_city.png
├── data_processing.py
├── etl_pipeline.py
├── visualizations.py
├── requirements.txt
├── sales_summary.txt
├── etl_pipeline_YYYYMMDD_HHMMSS.log
├── README.md
└── .gitignore
```

The CSV files, generated report, and charts shown above are local project data
and outputs; they are intentionally excluded from the public Git repository.
When using a fresh clone, place `ecommerce_orders_raw_dirty.csv` in the `Data/`
folder before running the pipeline. The cleaned CSV, report, and charts are
created locally by the pipeline.

New runs create log files using the
`etl_pipeline_YYYYMMDD_HHMMSS.log` naming pattern. Python cache files and other
local temporary files are not shown.

## ETL Workflow

1. **Extract:** Read `Data/ecommerce_orders_raw_dirty.csv`.
2. **Check the schema:** Confirm the required order columns are present.
3. **Transform:** Clean values, remove invalid rows and duplicates, standardize
   text, and correct total amounts.
4. **Validate:** Check the cleaned data for missing values, duplicate records
   and order IDs, invalid quantities and prices, invalid dates, and incorrect
   total amounts.
5. **Load:** Save the cleaned data to
   `Data/ecommerce_orders_clean.csv`.
6. **Analyze:** Display sales and order summaries.
7. **Report and visualize:** Create `sales_summary.txt` and save four charts
   under `Visualizations/`.
8. **Log:** Write pipeline activity to a timestamped log file in the project
   root.

## Data Cleaning and Validation

The cleaning step:

- Converts numeric fields to numbers and fills missing numeric values with the
  column median.
- Fills missing text values with `Unknown`.
- Converts order dates to dates and removes rows with invalid dates.
- Removes exact duplicate records.
- Trims and standardizes selected text values.
- Removes rows with a quantity of zero or less, or a negative unit price.
- Recalculates `total_amount` when it differs from
  `quantity * unit_price - discount_amount`.

The validation step checks that required columns exist and checks the cleaned
data for missing values, duplicate records, duplicate order IDs, valid
quantities and prices, valid order dates, and correctly calculated totals.
Data quality problems are logged; missing required columns stop processing
with an error.

## Sales Analysis

The pipeline reports:

- Total sales, unique order count, and average order value.
- Sales by order status and by city.
- The top five products by sales.
- Order counts by payment method.
- Order counts and sales by month.

### Understanding the Sales Metrics

**Total sales** is the sum of `total_amount` across all rows, regardless of
order status. It includes delivered, returned, cancelled, shipped, and
unknown-status orders, so it must **not** be described as completed revenue.

The sales-by-status breakdown reports each status separately. Its **Delivered**
row is the delivered-sales subtotal; it is distinct from the all-status total.
The current pipeline does not exclude returned or cancelled orders from total
sales.

## Visualizations

Each pipeline run creates or replaces these PNG files using the cleaned CSV:

- `Visualizations/monthly_sales_trend.png` — sales totals by calendar month.
- `Visualizations/top_5_products_by_sales.png` — the five products with the
  highest sales totals.
- `Visualizations/sales_by_order_status.png` — sales totals grouped by order
  status.
- `Visualizations/sales_by_city.png` — sales totals grouped by city.

## Installation

Open a terminal in the project folder. To create and activate a virtual
environment in PowerShell, run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run the Project

From the project folder, run:

```powershell
python etl_pipeline.py
```

## Output Files

- Cleaned dataset: `Data/ecommerce_orders_clean.csv`
- Sales report: `sales_summary.txt`
- Timestamped run logs: `etl_pipeline_YYYYMMDD_HHMMSS.log`
- Charts: the four PNG files in `Visualizations/`

## Future Improvements

- Add automated tests for cleaning, validation, and report calculations.
- Add a separate headline delivered-sales metric and clearly defined revenue
  rules for returned and cancelled orders.
- Add row-count summaries for each cleaning step.
- Make the data paths and cleaning rules configurable.
- Archive or remove the older commented-out development examples in
  `etl_pipeline.py` after confirming they are no longer needed.
