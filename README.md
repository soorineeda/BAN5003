
# Identifying the Top Five Product Categories by Sales Revenue at Olist

## 1. Project Summary

This project analyzes historical Olist sales data to identify the five product categories generating the highest sales revenue and help the VP of Seller Operations identify categories for further seller-support assessment. The dataset includes 96,478 delivered orders dated September 15, 2016, through August 29, 2018. After excluding order items with missing or blank product categories, the analysis includes 73 valid categories. The five highest-revenue categories collectively generated **R$5,266,320.62**, representing **40.35%** of the **R$13,050,771.48** total categorized product revenue. Revenue rankings alone do not establish which sellers need support or whether an intervention will be effective.

| Rank | Product Category | Distinct Orders | Revenue (R$) |
|---|---|---:|---:|
| 1 | beleza_saude | 8,647 | 1,233,131.72 |
| 2 | relogios_presentes | 5,495 | 1,166,176.98 |
| 3 | cama_mesa_banho | 9,272 | 1,023,434.76 |
| 4 | esporte_lazer | 7,530 | 954,852.55 |
| 5 | informatica_acessorios | 6,530 | 888,724.61 |

Distinct order counts are calculated separately for each category. An order containing products from multiple categories may appear in more than one category count.

## 2. Installation

### Prerequisites

- Python 3.14 (tested using Python 3.14.7)
- PostgreSQL 17 and its command-line tools for restoring the included database backup
- Git

Ensure that PostgreSQL is running and that `psql`, `createdb`, and `pg_restore` are available in your terminal.

Clone the repository:

```bash
git clone https://github.com/soorineeda/BAN5003.git
cd BAN5003
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

On Windows, use `.venv\Scripts\activate` instead.

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

The project uses the following main libraries:

- pandas — Data processing and CSV generation
- matplotlib — Data visualization
- psycopg — PostgreSQL database connectivity

All installed project dependencies are pinned to their exact versions in `requirements.txt`, generated using `python -m pip freeze` from the tested virtual environment.

## 3. Data Load

The analysis uses three tables from the Olist PostgreSQL database:

- `olist.orders`
- `olist.order_items`
- `olist.products`

Only delivered orders with valid product categories are included. A total of 1,537 delivered order items with missing or blank product category names are excluded.

Sales revenue is calculated as the sum of product prices, excluding freight charges. Distinct orders are counted within each product category.

### PostgreSQL Database Setup

The PostgreSQL custom-format database backup is included in the repository:

`data/olist_postgres_v17.dump`

No separate dataset download is required.

The backup uses archive format 1.16, which cannot be read by PostgreSQL 16's `pg_restore`. Use PostgreSQL 17 for the database restoration.

Create a new database to avoid modifying an existing Olist database:

```bash
createdb -h localhost -p 5432 -U postgres olist_project
```

Restore the included backup:

```bash
pg_restore -h localhost -p 5432 -U postgres --no-owner --no-privileges --exit-on-error -d olist_project data/olist_postgres_v17.dump
```

Verify that the database was restored:

```bash
psql -h localhost -p 5432 -U postgres -d olist_project -c "SELECT COUNT(*) FROM olist.orders;"
```

The expected result is **99,441 records** in the `olist.orders` table.

These commands assume PostgreSQL is running locally on port 5432 and the PostgreSQL username is `postgres`. Adjust the host, port, and username if your configuration differs.

If you already have the same Olist dataset loaded in PostgreSQL, you may use that database instead of restoring another copy.

### Database Connection Configuration

The Python script reads database connection settings from environment variables.

For macOS or Linux, configure the following:

```bash
export DB_NAME=olist_project
export DB_HOST=localhost
export DB_PORT=5432
export DB_USER=postgres
```

If using an existing database, replace `olist_project` with its exact database name. Database names are case-sensitive when supplied as connection parameters.

If PostgreSQL requires a password, enter it securely:

```bash
export DB_PASSWORD="$(python -c 'import getpass; print(getpass.getpass("Enter PostgreSQL password: "))')"
```

Enter your PostgreSQL password when prompted.

Do not commit database credentials or passwords to GitHub.

### SQL Data Extraction

The SQL query is stored in:

`sql/category_revenue.sql`

The query joins the orders, order_items, and products tables to calculate total product revenue and distinct order counts for each category.

Results are grouped by product category and ranked by total revenue. The Python script executes the SQL file directly, so no manual CSV export is required.

## 4. Run the Analysis

After installing dependencies and configuring the PostgreSQL database connection, run the analysis from the repository root:

```bash
python src/revenue_analysis.py
```

The Python script performs the following operations:

1. Connects to the PostgreSQL database.
2. Executes the SQL query stored in `sql/category_revenue.sql`.
3. Loads the query results into a pandas DataFrame.
4. Validates the category and revenue data.
5. Sorts product categories by total sales revenue.
6. Identifies the five highest-revenue categories.
7. Calculates the top-five revenue contribution.
8. Generates CSV output files and a revenue visualization.

### Expected Results

Successful execution should produce:

```text
OLIST PRODUCT CATEGORY REVENUE ANALYSIS
---------------------------------------
Total categories analyzed: 73
Total categorized revenue: R$ 13,050,771.48
Top five revenue: R$ 5,266,320.62
Top five revenue share: 40.35%
```

No random sampling or machine learning model training is performed. Therefore, a random seed is not required.

### Reproducibility Verification

On November 29, 2026, a team member tested the project using a fresh GitHub clone and a newly created Python virtual environment on a separate Mac.

The test successfully installed the dependencies, connected to an existing Olist database running PostgreSQL 16.15, executed the SQL query through Python, and regenerated all three output files.

All reported revenue figures, category rankings, and distinct order counts matched the original results. Both regenerated CSV files were identical to the committed versions.

The included PostgreSQL 17 backup could not be restored using PostgreSQL 16's command-line tools. Therefore, the analysis was reproduced using the existing Olist database, while restoration of the included backup remains unverified on this test machine.

## 5. Where Results Live

The Python script automatically generates output files in the `outputs/` directory.

| File | Description |
|---|---|
| `outputs/category_revenue.csv` | Revenue and distinct order counts for all 73 categories; supports total categorized revenue |
| `outputs/top_5_categories.csv` | Five highest-revenue categories; supports category rankings, order counts, and top-five revenue |
| `outputs/top_10_revenue.png` | Horizontal bar chart of the top 10 categories by revenue |

The top-five revenue share is calculated by the Python script using the category revenue results and is displayed in the terminal output.

### Supporting Files

| File | Description |
|---|---|
| `data/olist_postgres_v17.dump` | PostgreSQL database backup |
| `sql/category_revenue.sql` | SQL query used for data extraction |
| `src/revenue_analysis.py` | Python analysis and visualization script |
| `requirements.txt` | Exact Python dependency versions |
| `ai/prompts/2026-11-26_findings_review.md` | AI-assisted review of findings and business communication |
| `ai/prompts/2026-11-29_seller_support.md` | AI-assisted seller-support recommendations and human-review documentation |

### AI Component

ChatGPT was used to review how the analytical findings were communicated to a nontechnical business audience and to help develop preliminary seller-support recommendations based on the validated results.

The AI component does not generate or replace the revenue calculations performed using SQL and Python.

The recommendations are subject to team review to ensure they are consistent with the available data and do not introduce unsupported claims.

Revenue rankings are intended to identify categories for further evaluation rather than independently establish seller-support needs.
