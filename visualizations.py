import logging
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
CLEAN_FILE = BASE_DIR / "Data" / "ecommerce_orders_clean.csv"
VISUALIZATIONS_DIR = BASE_DIR / "Visualizations"


def _save_chart(figure, filename):
    chart_path = VISUALIZATIONS_DIR / filename

    try:
        figure.tight_layout()
        figure.savefig(chart_path, dpi=150, bbox_inches="tight")
    finally:
        plt.close(figure)

    logging.info("Chart saved: %s", chart_path)
    return chart_path


def create_visualizations():
    logging.info("Creating sales visualizations")

    if not CLEAN_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned data file was not found: {CLEAN_FILE}"
        )

    df = pd.read_csv(CLEAN_FILE)
    required_columns = {
        "order_date",
        "product_name",
        "order_status",
        "city",
        "total_amount"
    }
    missing_columns = sorted(required_columns.difference(df.columns))

    if missing_columns:
        raise ValueError(
            "Cleaned data is missing columns needed for charts: "
            + ", ".join(missing_columns)
        )

    if df.empty:
        raise ValueError(
            f"Cleaned data file has no rows to chart: {CLEAN_FILE}"
        )

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )
    if df["order_date"].isna().any():
        raise ValueError(
            "Cleaned data contains missing or invalid order dates; "
            "monthly sales chart cannot be created."
        )

    df["total_amount"] = pd.to_numeric(
        df["total_amount"],
        errors="coerce"
    )
    if df["total_amount"].isna().any():
        raise ValueError(
            "Cleaned data contains missing or invalid total_amount values; "
            "sales charts cannot be created."
        )

    VISUALIZATIONS_DIR.mkdir(parents=True, exist_ok=True)
    chart_paths = []

    monthly_sales = (
        df.groupby(df["order_date"].dt.to_period("M"))["total_amount"]
        .sum()
        .sort_index()
    )
    month_positions = range(len(monthly_sales))
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.plot(
        month_positions,
        monthly_sales.values,
        marker="o",
        color="#2a6f97"
    )
    axis.set_title("Monthly Sales Trend")
    axis.set_xlabel("Month")
    axis.set_ylabel("Sales Amount")
    axis.set_xticks(month_positions)
    axis.set_xticklabels(
        monthly_sales.index.astype(str),
        rotation=45,
        ha="right"
    )
    axis.grid(axis="y", alpha=0.3)
    chart_paths.append(
        _save_chart(figure, "monthly_sales_trend.png")
    )

    top_products = (
        df.groupby("product_name")["total_amount"]
        .sum()
        .nlargest(5)
        .sort_values()
    )
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.barh(
        top_products.index.astype(str),
        top_products.values,
        color="#4c956c"
    )
    axis.set_title("Top 5 Products by Sales")
    axis.set_xlabel("Sales Amount")
    axis.set_ylabel("Product")
    axis.grid(axis="x", alpha=0.3)
    chart_paths.append(
        _save_chart(figure, "top_5_products_by_sales.png")
    )

    status_sales = (
        df.groupby("order_status")["total_amount"]
        .sum()
        .sort_values()
    )
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.barh(
        status_sales.index.astype(str),
        status_sales.values,
        color="#f4a261"
    )
    axis.set_title("Sales by Order Status")
    axis.set_xlabel("Sales Amount")
    axis.set_ylabel("Order Status")
    axis.grid(axis="x", alpha=0.3)
    chart_paths.append(
        _save_chart(figure, "sales_by_order_status.png")
    )

    city_sales = (
        df.groupby("city")["total_amount"]
        .sum()
        .sort_values()
    )
    figure, axis = plt.subplots(figsize=(10, 6))
    axis.barh(
        city_sales.index.astype(str),
        city_sales.values,
        color="#e76f51"
    )
    axis.set_title("Sales by City")
    axis.set_xlabel("Sales Amount")
    axis.set_ylabel("City")
    axis.grid(axis="x", alpha=0.3)
    chart_paths.append(
        _save_chart(figure, "sales_by_city.png")
    )

    logging.info(
        "Created %s sales visualizations in %s",
        len(chart_paths),
        VISUALIZATIONS_DIR
    )
    return chart_paths
