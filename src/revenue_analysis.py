import os
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import psycopg


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
SQL_FILE = BASE_DIR / "sql" / "category_revenue.sql"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_category_revenue():
    """Execute the SQL file against PostgreSQL and return category revenue."""

    query = SQL_FILE.read_text(encoding="utf-8")

    with psycopg.connect(
        dbname=os.getenv("DB_NAME", "olist"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)

            columns = [column.name for column in cursor.description]
            rows = cursor.fetchall()

    return pd.DataFrame(rows, columns=columns)


def validate_and_sort(df):
    """Validate SQL results and sort categories by revenue."""

    required_columns = {
        "product_category",
        "total_orders",
        "total_revenue"
    }

    # Verify required columns exist
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing expected SQL columns: {sorted(missing_columns)}"
        )

    # Verify results are not empty
    if df.empty:
        raise ValueError("SQL returned no product categories.")

    # Check for missing or blank categories
    if df["product_category"].isna().any():
        raise ValueError("Missing product categories detected.")

    if df["product_category"].astype(str).str.strip().eq("").any():
        raise ValueError("Blank product categories detected.")

    # Check for duplicate categories
    if df["product_category"].duplicated().any():
        raise ValueError("Duplicate product categories detected.")

    # Convert PostgreSQL numeric values to numeric pandas columns
    df["total_revenue"] = pd.to_numeric(
        df["total_revenue"],
        errors="raise"
    )

    df["total_orders"] = pd.to_numeric(
        df["total_orders"],
        errors="raise"
    )

    # Check for missing numeric values
    if df[["total_revenue", "total_orders"]].isna().any().any():
        raise ValueError("Missing numeric values detected.")

    # Check for negative values
    if (df["total_revenue"] < 0).any():
        raise ValueError("Negative revenue values detected.")

    if (df["total_orders"] < 0).any():
        raise ValueError("Negative order counts detected.")

    # Sort categories by revenue (highest first)
    df = df.sort_values(
        ["total_revenue", "product_category"],
        ascending=[False, True]
    ).reset_index(drop=True)

    return df


def main():

    # Step 1: Load revenue data from PostgreSQL
    df = load_category_revenue()

    # Step 2: Validate and sort results
    df = validate_and_sort(df)

    # Step 3: Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Step 4: Save all category revenue results
    df.to_csv(
        OUTPUT_DIR / "category_revenue.csv",
        index=False
    )

    # Step 5: Extract top five categories
    top_five = df.head(5).copy()

    top_five.to_csv(
        OUTPUT_DIR / "top_5_categories.csv",
        index=False
    )

    # Step 6: Calculate revenue contribution
    total_revenue = df["total_revenue"].sum()

    if total_revenue <= 0:
        raise ValueError("Total categorized revenue must be positive.")

    top_five_revenue = top_five["total_revenue"].sum()

    top_five_share = (
        top_five_revenue / total_revenue
    ) * 100

    # Step 7: Display analytical results
    print("\nOLIST PRODUCT CATEGORY REVENUE ANALYSIS")
    print("---------------------------------------")

    print(f"Total categories analyzed: {len(df)}")
    print(f"Total categorized revenue: R$ {total_revenue:,.2f}")
    print(f"Top five revenue: R$ {top_five_revenue:,.2f}")
    print(f"Top five revenue share: {top_five_share:.2f}%")

    print("\nTOP FIVE CATEGORIES")
    print(top_five.to_string(index=False))

    # Step 8: Generate top 10 revenue chart
    top_ten = df.head(10).sort_values("total_revenue")

    plt.figure(figsize=(12, 7))

    plt.barh(
        top_ten["product_category"],
        top_ten["total_revenue"]
    )

    plt.xlabel("Revenue (R$)")
    plt.ylabel("Product Category")
    plt.title("Top 10 Olist Product Categories by Sales Revenue")

    plt.tight_layout()

    # Step 9: Save visualization
    plt.savefig(
        OUTPUT_DIR / "top_10_revenue.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nOutputs saved successfully to the outputs/ directory.")


if __name__ == "__main__":
    main()