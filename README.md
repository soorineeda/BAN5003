# Identifying the Top Five Product Categories by Sales Revenue at Olist

## 1. Project Summary

This project analyzes historical Olist sales data to identify the five product categories generating the highest product sales revenue. The results help the VP of Seller Operations identify categories for further seller-support assessment. Revenue rankings alone do not establish which sellers need support or whether an intervention will be effective.

The dataset includes 96,478 delivered orders dated September 15, 2016, through August 29, 2018. The analysis excludes order items with missing or blank product categories and includes 73 valid categories.

The five highest-revenue categories collectively generated **R$5,266,320.62**, representing **40.35%** of the **R$13,050,771.48** total categorized product revenue.

| Rank | Product Category | Distinct Orders | Revenue (R$) |
|---|---|---:|---:|
| 1 | beleza_saude | 8,647 | 1,233,131.72 |
| 2 | relogios_presentes | 5,495 | 1,166,176.98 |
| 3 | cama_mesa_banho | 9,272 | 1,023,434.76 |
| 4 | esporte_lazer | 7,530 | 954,852.55 |
| 5 | informatica_acessorios | 6,530 | 888,724.61 |

Distinct order counts are calculated separately for each category. An order containing products from multiple categories may appear in more than one category count.

## 2. Installation

This project requires Python 3, PostgreSQL, and the Python libraries listed in `requirements.txt`.

Clone the repository and navigate to the project directory.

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

The project uses the following libraries:

- pandas — Data processing and CSV generation
- matplotlib — Data visualization
- psycopg — PostgreSQL database connectivity

All required Python dependencies are pinned to specific versions in `requirements.txt`.

## 3. Data Load

The analysis uses the Olist PostgreSQL database.

Three tables are required:

- `olist.orders`
- `olist.order_items`
- `olist.products`

Only delivered orders with valid product categories are included.

Product categories with missing or blank names are excluded.

Sales revenue is calculated as the sum of product prices, excluding freight charges. Distinct orders are counted within each product category.

### PostgreSQL Database Setup

The analysis requires the same Olist database backup used by the project team.

The backup file is named:

`olist_postgres.dump`

The database backup must be obtained separately from the project team or from an accessible dataset location provided with the submission.

Create the PostgreSQL database:

```bash
createdb olist
```

Check the database backup format:

```bash
file /path/to/olist_postgres.dump
```

For a PostgreSQL custom-format backup, restore the database using:

```bash
pg_restore --no-owner --no-privileges -d olist /path/to/olist_postgres.dump
```

If the backup is a plain-text SQL file, restore it using:

```bash
psql -d olist -f /path/to/olist_postgres.dump
```

These commands assume PostgreSQL is running and the user has the necessary permissions. The restore procedure may need adjustment depending on the backup format and database configuration.

Verify the database connection:

```bash
psql -d olist -c "SELECT COUNT(*) FROM olist.orders;"
```

The database used in this project contains **99,441 records** in the `olist.orders` table.

### Database Connection Configuration

By default, the Python script connects to a PostgreSQL database named `olist` using local connection settings.

If different database credentials are required, configure the following environment variables:

```bash
export DB_NAME=olist
export DB_HOST=localhost
export DB_PORT=5432
export DB_USER=your_postgres_username
```

If PostgreSQL requires a password, configure `DB_PASSWORD` securely.

Do not commit database credentials or passwords to GitHub.

### SQL Data Extraction

The SQL query is stored in:

`sql/category_revenue.sql`

The query joins the orders, order_items, and products tables to calculate total product revenue and distinct order counts for each category.

Results are grouped by product category and ranked by total revenue.

## 4. Run the Analysis

After installing dependencies and restoring the PostgreSQL database, run the analysis from the repository root:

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

The results identify the five categories generating the highest product revenue.

No random sampling or machine learning model training is performed. Therefore, a random seed is not required.

## 5. Where Results Live

The Python script automatically generates output files in the `outputs/` directory.

| File | Description |
|---|---|
| `outputs/category_revenue.csv` | Revenue and distinct order counts for all 73 product categories |
| `outputs/top_5_categories.csv` | Five highest-revenue categories |
| `outputs/top_10_revenue.png` | Horizontal bar chart of the top 10 categories by revenue |

### Supporting Files

| File | Description |
|---|---|
| `sql/category_revenue.sql` | SQL query used for data extraction |
| `src/revenue_analysis.py` | Python analysis and visualization script |
| `requirements.txt` | Required Python dependencies |
| `ai/prompts/2026-11-29_seller_support.md` | AI prompt, response, and human-review documentation |

### AI Component

ChatGPT was used to help develop preliminary seller-support recommendations based on the validated analytical results.

The AI component does not generate or replace the revenue calculations performed using SQL and Python.

The recommendations are reviewed by the project team to ensure they are consistent with the available data and do not introduce unsupported claims.

Revenue rankings are intended to identify categories for further evaluation rather than independently establish seller-support needs.