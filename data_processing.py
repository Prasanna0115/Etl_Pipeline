
import pandas as pd
from pathlib import Path
import logging

# Find the folder where this Python file is located
BASE_DIR = Path(__file__).resolve().parent

# Raw data file path
RAW_FILE = BASE_DIR / "Data" / "ecommerce_orders_raw_dirty.csv"

REQUIRED_COLUMNS = (
    "order_id",
    "order_date",
    "customer_id",
    "product_id",
    "product_name",
    "category",
    "quantity",
    "unit_price",
    "discount_pct",
    "discount_amount",
    "total_amount",
    "payment_method",
    "order_status",
    "city",
    "state"
)


def validate_required_columns(df):
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        message = (
            "Input data is missing required columns: "
            + ", ".join(missing_columns)
        )
        logging.error(message)
        raise ValueError(message)

    logging.info(
        "Required-column check passed: %s columns found",
        len(REQUIRED_COLUMNS)
    )


def _log_quality_check(check_name, issue_count, details):
    if issue_count:
        logging.warning(
            "Data quality check failed - %s: %s",
            check_name,
            details
        )
    else:
        logging.info("Data quality check passed - %s", check_name)


def validate_cleaned_data(df):
    missing_by_column = df.isna().sum()
    missing_count = int(missing_by_column.sum())
    if missing_count:
        columns_with_missing_values = ", ".join(
            missing_by_column[missing_by_column > 0].index
        )
        missing_details = (
            f"{missing_count} missing value(s) in: "
            f"{columns_with_missing_values}"
        )
    else:
        missing_details = "No missing values found"
    _log_quality_check(
        "Missing values",
        missing_count,
        missing_details
    )

    duplicate_record_count = int(df.duplicated().sum())
    _log_quality_check(
        "Duplicate records",
        duplicate_record_count,
        f"{duplicate_record_count} duplicate record(s) found"
    )

    duplicate_order_id_count = int(
        df["order_id"].duplicated(keep=False).sum()
    )
    _log_quality_check(
        "Duplicate order IDs",
        duplicate_order_id_count,
        f"{duplicate_order_id_count} row(s) have a duplicate order ID"
    )

    quantity = pd.to_numeric(df["quantity"], errors="coerce")
    invalid_quantity_count = int(
        (quantity.isna() | (quantity <= 0)).sum()
    )
    _log_quality_check(
        "Valid quantities",
        invalid_quantity_count,
        f"{invalid_quantity_count} row(s) have a missing, invalid, or "
        "non-positive quantity"
    )

    unit_price = pd.to_numeric(df["unit_price"], errors="coerce")
    invalid_unit_price_count = int(
        (unit_price.isna() | (unit_price < 0)).sum()
    )
    _log_quality_check(
        "Valid unit prices",
        invalid_unit_price_count,
        f"{invalid_unit_price_count} row(s) have a missing, invalid, or "
        "negative unit price"
    )

    order_dates = pd.to_datetime(df["order_date"], errors="coerce")
    invalid_date_count = int(order_dates.isna().sum())
    _log_quality_check(
        "Valid order dates",
        invalid_date_count,
        f"{invalid_date_count} row(s) have a missing or invalid order date"
    )

    amount_columns = df[
        ["quantity", "unit_price", "discount_amount", "total_amount"]
    ].apply(pd.to_numeric, errors="coerce")
    expected_total = (
        amount_columns["quantity"] * amount_columns["unit_price"]
        - amount_columns["discount_amount"]
    )
    invalid_total = (
        amount_columns.isna().any(axis=1) |
        ((amount_columns["total_amount"] - expected_total).abs() > 0.01)
    )
    total_issue_count = int(invalid_total.sum())
    _log_quality_check(
        "Total amount calculations",
        total_issue_count,
        f"{total_issue_count} row(s) have invalid inputs or an incorrect "
        "total_amount"
    )

    logging.info("Data quality checks completed")


def load_data():
    logging.info("Loading raw data")

    try:
        df = pd.read_csv(RAW_FILE)
    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"Raw input CSV file was not found: {RAW_FILE}"
        ) from error
    except pd.errors.EmptyDataError as error:
        raise pd.errors.EmptyDataError(
            f"Raw input CSV is empty or has no header: {RAW_FILE}"
        ) from error
    except pd.errors.ParserError as error:
        raise pd.errors.ParserError(
            f"Raw input CSV has an invalid format and could not be parsed: "
            f"{RAW_FILE}. {error}"
        ) from error
    except UnicodeDecodeError as error:
        raise ValueError(
            f"Raw input CSV could not be decoded. Check its text encoding: "
            f"{RAW_FILE}"
        ) from error
    except OSError as error:
        raise OSError(
            f"Could not read raw input CSV at {RAW_FILE}: {error}"
        ) from error

    logging.info("Raw data loaded successfully")
    logging.info("Raw data shape: %s", df.shape)

    return df


def clean_data(df):
    logging.info("Data cleaning started")

    validate_required_columns(df)

    df = df.copy()

    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    # Convert numeric columns and fill missing values
    numeric_columns = [
        "quantity",
        "unit_price",
        "discount_pct",
        "discount_amount",
        "total_amount"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        median_value = df[column].median()

        df[column] = df[column].fillna(median_value)

    # Fill missing text values
    text_columns = [
        "customer_id",
        "product_name",
        "category",
        "payment_method",
        "order_status",
        "city",
        "state"
    ]

    for column in text_columns:
        df[column] = df[column].fillna("Unknown")

    # Convert order_date to datetime
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    invalid_dates = df["order_date"].isnull().sum()

    logging.info("Invalid dates found: %s", invalid_dates)

    # Remove rows with invalid dates
    df = df.dropna(subset=["order_date"])

    # Remove duplicate rows
    duplicate_count = df.duplicated().sum()

    logging.info("Duplicate rows found: %s", duplicate_count)

    df = df.drop_duplicates()

    # Standardize text values
    for column in text_columns:
        df[column] = (
            df[column]
            .astype(str)
            .str.strip()
            .str.title()
        )

    # Remove invalid quantity and price rows
    invalid_rows = (
        (df["quantity"] <= 0) |
        (df["unit_price"] < 0)
    )

    logging.info(
        "Invalid quantity/price rows: %s",
        invalid_rows.sum()
    )

    df = df[~invalid_rows]

    # Correct incorrect total amounts
    expected_total = (
        df["quantity"] * df["unit_price"]
        - df["discount_amount"]
    )

    mismatch = (
        (df["total_amount"] - expected_total).abs() > 0.01
    )

    logging.info(
        "Incorrect total amounts found: %s",
        mismatch.sum()
    )

    df.loc[mismatch, "total_amount"] = expected_total[mismatch]

    validate_cleaned_data(df)

    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    logging.info("Data cleaning completed")
    logging.info("Cleaned data shape: %s", df.shape)

    return df
