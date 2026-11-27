# # # # # # # # import pandas as pd
# # # # # # # # print("ETL Pipeline Started")

# # # # # # # # # Read raw CSV file

# # # # # # # # df = pd.read_csv("Data/ecommerce_orders_raw_dirty.csv")
# # # # # # # # print(df.head())
# # # # # # # # print("Dataset shape:" , df.shape)
# # # # # # # # print("Column names:", df.columns.to_list())
# # # # # # # # print("Data type:", df.dtypes)
# # # # # # # # print("Missing values:", df.isnull().sum())
# # # # # # # # print("Rows containing missing values:")
# # # # # # # # missing_rows = df[df.isna().any(axis=1)]
# # # # # # # # print(missing_rows.head(10))
# # # # # # # # print("Total rows with missing values:", len(missing_rows))

# # # # # # # # # Load cleaned data for analysis
# # # # # # # # df_analysis = pd.read_csv("Data/ecommerce_orders_clean.csv")

# # # # # # # # print("Cleaned data loaded for analysis")


# # # # # # # # # Create a copy for cleaning
# # # # # # # # df_clean = df.copy()

# # # # # # # # # Fill missing numeric values with the column median
# # # # # # # # df_clean["quantity"] = df_clean["quantity"].fillna(
# # # # # # # #     df_clean["quantity"].median()
# # # # # # # # )

# # # # # # # # df_clean["unit_price"] = df_clean["unit_price"].fillna(
# # # # # # # #     df_clean["unit_price"].median()
# # # # # # # # )

# # # # # # # # # Fill missing text values with "Unknown"
# # # # # # # # text_columns = [
# # # # # # # #     "customer_id",
# # # # # # # #     "product_name",
# # # # # # # #     "payment_method",
# # # # # # # #     "order_status",
# # # # # # # #     "city",
# # # # # # # #     "state"
# # # # # # # # ]

# # # # # # # # for column in text_columns:
# # # # # # # #     df_clean[column] = df_clean[column].fillna("Unknown")

# # # # # # # # # Check missing values after cleaning
# # # # # # # # print("Missing values after cleaning:")
# # # # # # # # print(df_clean.isna().sum())

# # # # # # # # # Convert order_date to datetime
# # # # # # # # df_clean["order_date"] = pd.to_datetime(
# # # # # # # #     df_clean["order_date"],
# # # # # # # #     errors="coerce"
# # # # # # # # )

# # # # # # # # print("Order date data type:")
# # # # # # # # print(df_clean["order_date"].dtype)

# # # # # # # # print("Missing or invalid dates:")
# # # # # # # # print(df_clean["order_date"].isna().sum())

# # # # # # # # # Remove rows where order_date is missing or invalid
# # # # # # # # df_clean = df_clean.dropna(subset=["order_date"])

# # # # # # # # print("Dataset shape after removing invalid dates:")
# # # # # # # # print(df_clean.shape)

# # # # # # # # print("Missing order dates after cleaning:")
# # # # # # # # print(df_clean["order_date"].isna().sum())

# # # # # # # # # Check duplicate rows
# # # # # # # # duplicate_count = df_clean.duplicated().sum()

# # # # # # # # print("Duplicate rows found:", duplicate_count)

# # # # # # # # # Check duplicate rows
# # # # # # # # duplicate_count = df_clean.duplicated().sum()

# # # # # # # # print("Duplicate rows found:", duplicate_count)

# # # # # # # # # Standardize text columns
# # # # # # # # text_columns = [
# # # # # # # #     "product_name",
# # # # # # # #     "category",
# # # # # # # #     "payment_method",
# # # # # # # #     "order_status",
# # # # # # # #     "city",
# # # # # # # #     "state"
# # # # # # # # ]

# # # # # # # # for column in text_columns:
# # # # # # # #     df_clean[column] = (
# # # # # # # #         df_clean[column]
# # # # # # # #         .astype("string")
# # # # # # # #         .str.strip()
# # # # # # # #         .str.title()
# # # # # # # #     )

# # # # # # # # print("Text standardization completed")

# # # # # # # # print("Unique city values:")
# # # # # # # # print(df_clean["city"].unique())


# # # # # # # # # Check invalid numeric values

# # # # # # # # print("Quantity values less than or equal to zero:")
# # # # # # # # print(df_clean[df_clean["quantity"] <= 0][
# # # # # # # #     ["order_id", "quantity"]
# # # # # # # # ])

# # # # # # # # print("Unit prices less than zero:")
# # # # # # # # print(df_clean[df_clean["unit_price"] < 0][
# # # # # # # #     ["order_id", "unit_price"]
# # # # # # # # ])

# # # # # # # # print("Discount percentages outside 0 to 100:")
# # # # # # # # print(df_clean[
# # # # # # # #     (df_clean["discount_pct"] < 0) |
# # # # # # # #     (df_clean["discount_pct"] > 100)
# # # # # # # # ][["order_id", "discount_pct"]])


# # # # # # # # # Remove rows with invalid quantity or unit price
# # # # # # # # df_clean = df_clean[
# # # # # # # #     (df_clean["quantity"] > 0) &
# # # # # # # #     (df_clean["unit_price"] >= 0)
# # # # # # # # ]

# # # # # # # # print("Dataset shape after numeric validation:")
# # # # # # # # print(df_clean.shape)

# # # # # # # # (df_clean["quantity"] > 0) ,
# # # # # # # # (df_clean["unit_price"] >= 0)


# # # # # # # # # Calculate expected total amount
# # # # # # # # df_clean["expected_total"] = (
# # # # # # # #     df_clean["quantity"] * df_clean["unit_price"]
# # # # # # # #     - df_clean["discount_amount"]
# # # # # # # # )

# # # # # # # # # Find rows where total_amount does not match expected_total
# # # # # # # # df_clean["total_mismatch"] = (
# # # # # # # #     (df_clean["total_amount"] - df_clean["expected_total"]).abs() > 0.01
# # # # # # # # )

# # # # # # # # print("Rows with incorrect total_amount:")
# # # # # # # # print(
# # # # # # # #     df_clean[df_clean["total_mismatch"]][
# # # # # # # #         ["order_id", "quantity", "unit_price",
# # # # # # # #          "discount_amount", "total_amount", "expected_total"]
# # # # # # # #     ]
# # # # # # # # )

# # # # # # # # print(
# # # # # # # #     "Total mismatched orders:",
# # # # # # # #     df_clean["total_mismatch"].sum()
# # # # # # # # )

# # # # # # # # df_clean = df_clean.drop_duplicates()
# # # # # # # # print("Shape after removing duplicates:", df_clean.shape)

# # # # # # # # # Correct total_amount for rows with mismatched totals
# # # # # # # # df_clean.loc[
# # # # # # # #     df_clean["total_mismatch"], "total_amount"
# # # # # # # # ] = df_clean.loc[
# # # # # # # #     df_clean["total_mismatch"], "expected_total"
# # # # # # # # ]

# # # # # # # # print("Incorrect totals corrected")


# # # # # # # # # Verify total_amount again
# # # # # # # # expected_total = (
# # # # # # # #     df_clean["quantity"] * df_clean["unit_price"]
# # # # # # # #     - df_clean["discount_amount"]
# # # # # # # # )

# # # # # # # # remaining_mismatches = (
# # # # # # # #     (df_clean["total_amount"] - expected_total).abs() > 0.01
# # # # # # # # ).sum()

# # # # # # # # print("Remaining total mismatches:", remaining_mismatches)


# # # # # # # # # Remove temporary validation columns
# # # # # # # # df_clean = df_clean.drop(
# # # # # # # #     columns=["expected_total", "total_mismatch"]
# # # # # # # # )

# # # # # # # # # Save cleaned dataset
# # # # # # # # df_clean.to_csv(
# # # # # # # #     "Data/ecommerce_orders_clean.csv",
# # # # # # # #     index=False
# # # # # # # # )

# # # # # # # # print("Cleaned dataset saved")
# # # # # # # # print("Final dataset shape:", df_clean.shape)


# # # # # # # # # Verify the saved cleaned dataset
# # # # # # # # df_check = pd.read_csv("Data/ecommerce_orders_clean.csv")

# # # # # # # # print("Saved file verification")
# # # # # # # # print("Rows and columns:", df_check.shape)
# # # # # # # # print("Missing values:", df_check.isnull().sum().sum())
# # # # # # # # print("Duplicate rows:", df_check.duplicated().sum())

# # # # # # # # # Calculate total sales
# # # # # # # # total_sales = df_analysis["total_amount"].sum()

# # # # # # # # print("Total sales:", round(total_sales, 2))

# # # # # # # # # Count unique orders
# # # # # # # # total_orders = df_analysis["order_id"].nunique()

# # # # # # # # print("Total orders:", total_orders)

# # # # # # # # # Calculate average order value
# # # # # # # # average_order_value = total_sales / total_orders

# # # # # # # # print("Average order value:", round(average_order_value, 2))


# # # # # # # # # Sales by order status
# # # # # # # # def sales_by_status(df):
# # # # # # # #     result = (
# # # # # # # #         df.groupby("order_status")["total_amount"]
# # # # # # # #         .sum()
# # # # # # # #         .sort_values(ascending=False)
# # # # # # # #     )

# # # # # # # #     print("\nSales by order status:")
# # # # # # # #     print(result.round(2))


# # # # # # # # # Call the function
# # # # # # # # sales_by_status(df_analysis)

# # # # # # # # print("\nSales by order status:")
# # # # # # # # print(sales_by_status.round(2))

# # # # # # # # # Sales by city
# # # # # # # # sales_by_city = (
# # # # # # # #     df_analysis.groupby("city")["total_amount"]
# # # # # # # #     .sum()
# # # # # # # #     .sort_values(ascending=False)
# # # # # # # # )

# # # # # # # # print("\nSales by city:")
# # # # # # # # print(sales_by_city.round(2))

# # # # # # # # # Top 5 products by sales
# # # # # # # # sales_by_product = (
# # # # # # # #     df_analysis.groupby("product_name")["total_amount"]
# # # # # # # #     .sum()
# # # # # # # #     .sort_values(ascending=False)
# # # # # # # #     .head(5)
# # # # # # # # )

# # # # # # # # print("\nTop 5 products by sales:")
# # # # # # # # print(sales_by_product.round(2))

# # # # # # # # # Number of orders by payment method
# # # # # # # # orders_by_payment = (
# # # # # # # #     df_analysis.groupby("payment_method")["order_id"]
# # # # # # # #     .nunique()
# # # # # # # #     .sort_values(ascending=False)
# # # # # # # # )

# # # # # # # # print("\nOrders by payment method:")
# # # # # # # # print(orders_by_payment)

# # # # # # # # # Orders by month
# # # # # # # # df_analysis["order_date"] = pd.to_datetime(df_analysis["order_date"])

# # # # # # # # df_analysis["order_month"] = (
# # # # # # # #     df_analysis["order_date"].dt.to_period("M")
# # # # # # # # )

# # # # # # # # orders_by_month = (
# # # # # # # #     df_analysis.groupby("order_month")["order_id"]
# # # # # # # #     .nunique()
# # # # # # # #     .sort_index()
# # # # # # # # )

# # # # # # # # print("\nOrders by month:")
# # # # # # # # print(orders_by_month)

# # # # # # # # # Sales amount by month
# # # # # # # # sales_by_month = (
# # # # # # # #     df_analysis.groupby("order_month")["total_amount"]
# # # # # # # #     .sum()
# # # # # # # #     .sort_index()
# # # # # # # # )

# # # # # # # # print("\nSales amount by month:")
# # # # # # # # print(sales_by_month.round(2))
# # # # # # # # # ["order_id"].nunique()
# # # # # # # # # ["total_amount"].sum()

# # # # # # # # # Delivered-only sales
# # # # # # # # delivered_sales = df_analysis.loc[
# # # # # # # #     df_analysis["order_status"] == "Delivered",
# # # # # # # #     "total_amount"
# # # # # # # # ].sum()

# # # # # # # # print("\nDelivered-only sales:")
# # # # # # # # print(round(delivered_sales, 2))

# # # # # # # # df_analysis.loc[
# # # # # # # #     df_analysis["order_status"] == "Delivered",
# # # # # # # #     "total_amount"
# # # # # # # # ].sum()


# # # # # # # # df_analysis = pd.read_csv("Data/ecommerce_orders_clean.csv")

# # # # # # # # # Function to load cleaned data
# # # # # # # # def load_data():
# # # # # # # #     df = pd.read_csv("Data/ecommerce_orders_clean.csv")
# # # # # # # #     return df


# # # # # # # # # Load data for analysis
# # # # # # # # df_analysis = load_data()

# # # # # # # # # total_sales = df_analysis["total_amount"].sum()
# # # # # # # # # total_orders = df_analysis["order_id"].nunique()
# # # # # # # # # average_order_value = total_sales / total_orders

# # # # # # # # # print("Total sales:", round(total_sales, 2))
# # # # # # # # # print("Total orders:", total_orders)
# # # # # # # # # print("Average order value:", round(average_order_value, 2))


# # # # # # # # # Function to analyze basic sales metrics
# # # # # # # # def analyze_data(df):
# # # # # # # #     total_sales = df["total_amount"].sum()
# # # # # # # #     total_orders = df["order_id"].nunique()
# # # # # # # #     average_order_value = total_sales / total_orders

# # # # # # # #     print("Total sales:", round(total_sales, 2))
# # # # # # # #     print("Total orders:", total_orders)
# # # # # # # #     print("Average order value:", round(average_order_value, 2))


# # # # # # # # # Run basic analysis
# # # # # # # # analyze_data(df_analysis)



# # # # # # # import pandas as pd
# # # # # # # from pathlib import Path


# # # # # # # # ==========================================
# # # # # # # # 1. FILE PATHS
# # # # # # # # ==========================================

# # # # # # # DATA_FOLDER = Path("Data")

# # # # # # # RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"

# # # # # # # CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"


# # # # # # # # ==========================================
# # # # # # # # 2. LOAD RAW DATA
# # # # # # # # ==========================================

# # # # # # # def load_data():
# # # # # # #     print("\n========== LOADING RAW DATA ==========")

# # # # # # #     df = pd.read_csv(RAW_FILE)

# # # # # # #     print("Raw data loaded successfully")
# # # # # # #     print("Rows and columns:", df.shape)

# # # # # # #     return df


# # # # # # # # ==========================================
# # # # # # # # 3. CLEAN DATA
# # # # # # # # ==========================================

# # # # # # # def clean_data(df):
# # # # # # #     print("\n========== DATA CLEANING ==========")

# # # # # # #     # Make a copy so the original DataFrame is not modified directly
# # # # # # #     df = df.copy()

# # # # # # #     print("\nMissing values before cleaning:")
# # # # # # #     print(df.isnull().sum())

# # # # # # #     # --------------------------------------
# # # # # # #     # Fill missing numeric values
# # # # # # #     # --------------------------------------

# # # # # # #     numeric_columns = [
# # # # # # #         "quantity",
# # # # # # #         "unit_price",
# # # # # # #         "discount_pct",
# # # # # # #         "discount_amount",
# # # # # # #         "total_amount"
# # # # # # #     ]

# # # # # # #     for column in numeric_columns:
# # # # # # #         df[column] = pd.to_numeric(
# # # # # # #             df[column],
# # # # # # #             errors="coerce"
# # # # # # #         )

# # # # # # #         median_value = df[column].median()

# # # # # # #         df[column] = df[column].fillna(median_value)

# # # # # # #     # --------------------------------------
# # # # # # #     # Fill missing text values
# # # # # # #     # --------------------------------------

# # # # # # #     text_columns = [
# # # # # # #         "customer_id",
# # # # # # #         "product_name",
# # # # # # #         "category",
# # # # # # #         "payment_method",
# # # # # # #         "order_status",
# # # # # # #         "city",
# # # # # # #         "state"
# # # # # # #     ]

# # # # # # #     for column in text_columns:
# # # # # # #         df[column] = df[column].fillna("Unknown")

# # # # # # #     # --------------------------------------
# # # # # # #     # Convert order_date to datetime
# # # # # # #     # --------------------------------------

# # # # # # #     df["order_date"] = pd.to_datetime(
# # # # # # #         df["order_date"],
# # # # # # #         errors="coerce"
# # # # # # #     )

# # # # # # #     invalid_dates = df["order_date"].isnull().sum()

# # # # # # #     print("\nInvalid dates found:", invalid_dates)

# # # # # # #     # Remove rows with invalid dates
# # # # # # #     df = df.dropna(subset=["order_date"])

# # # # # # #     # --------------------------------------
# # # # # # #     # Remove duplicate rows
# # # # # # #     # --------------------------------------

# # # # # # #     duplicate_count = df.duplicated().sum()

# # # # # # #     print("Duplicate rows found:", duplicate_count)

# # # # # # #     df = df.drop_duplicates()

# # # # # # #     # --------------------------------------
# # # # # # #     # Standardize text columns
# # # # # # #     # --------------------------------------

# # # # # # #     for column in text_columns:
# # # # # # #         df[column] = (
# # # # # # #             df[column]
# # # # # # #             .astype(str)
# # # # # # #             .str.strip()
# # # # # # #             .str.title()
# # # # # # #         )

# # # # # # #     # --------------------------------------
# # # # # # #     # Remove invalid quantity and price
# # # # # # #     # --------------------------------------

# # # # # # #     invalid_rows = (
# # # # # # #         (df["quantity"] <= 0)
# # # # # # #         | (df["unit_price"] < 0)
# # # # # # #     )

# # # # # # #     print("Invalid quantity/price rows:", invalid_rows.sum())

# # # # # # #     df = df[~invalid_rows]

# # # # # # #     # --------------------------------------
# # # # # # #     # Calculate expected total amount
# # # # # # #     # --------------------------------------

# # # # # # #     expected_total = (
# # # # # # #         df["quantity"] * df["unit_price"]
# # # # # # #         - df["discount_amount"]
# # # # # # #     )

# # # # # # #     # --------------------------------------
# # # # # # #     # Correct mismatched total amounts
# # # # # # #     # --------------------------------------

# # # # # # #     mismatch = (
# # # # # # #         (df["total_amount"] - expected_total).abs()
# # # # # # #         > 0.01
# # # # # # #     )

# # # # # # #     print("Incorrect total amounts found:", mismatch.sum())

# # # # # # #     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

# # # # # # #     # --------------------------------------
# # # # # # #     # Final missing value check
# # # # # # #     # --------------------------------------

# # # # # # #     print("\nMissing values after cleaning:")
# # # # # # #     print(df.isnull().sum())

# # # # # # #     print("\nCleaned data shape:", df.shape)

# # # # # # #     return df


# # # # # # # # ==========================================
# # # # # # # # 4. SAVE CLEAN DATA
# # # # # # # # ==========================================

# # # # # # # def save_data(df):
# # # # # # #     print("\n========== SAVING CLEAN DATA ==========")

# # # # # # #     df.to_csv(CLEAN_FILE, index=False)

# # # # # # #     print("Clean data saved successfully")
# # # # # # #     print("File location:", CLEAN_FILE)


# # # # # # # # ==========================================
# # # # # # # # 5. LOAD CLEAN DATA FOR ANALYSIS
# # # # # # # # ==========================================

# # # # # # # def load_clean_data():
# # # # # # #     df = pd.read_csv(CLEAN_FILE)

# # # # # # #     df["order_date"] = pd.to_datetime(
# # # # # # #         df["order_date"],
# # # # # # #         errors="coerce"
# # # # # # #     )

# # # # # # #     return df


# # # # # # # # ==========================================
# # # # # # # # 6. BASIC SALES METRICS
# # # # # # # # ==========================================

# # # # # # # def analyze_data(df):
# # # # # # #     total_sales = df["total_amount"].sum()

# # # # # # #     total_orders = df["order_id"].nunique()

# # # # # # #     if total_orders > 0:
# # # # # # #         average_order_value = total_sales / total_orders
# # # # # # #     else:
# # # # # # #         average_order_value = 0

# # # # # # #     print("\n========== BASIC SALES METRICS ==========")

# # # # # # #     print("Total sales:", round(total_sales, 2))

# # # # # # #     print("Total orders:", total_orders)

# # # # # # #     print(
# # # # # # #         "Average order value:",
# # # # # # #         round(average_order_value, 2)
# # # # # # #     )


# # # # # # # # ==========================================
# # # # # # # # 7. SALES BY ORDER STATUS
# # # # # # # # ==========================================

# # # # # # # def sales_by_status(df):
# # # # # # #     result = (
# # # # # # #         df.groupby("order_status")["total_amount"]
# # # # # # #         .sum()
# # # # # # #         .sort_values(ascending=False)
# # # # # # #     )

# # # # # # #     print("\n========== SALES BY ORDER STATUS ==========")

# # # # # # #     print(result.round(2))


# # # # # # # # ==========================================
# # # # # # # # 8. SALES BY CITY
# # # # # # # # ==========================================

# # # # # # # def sales_by_city(df):
# # # # # # #     result = (
# # # # # # #         df.groupby("city")["total_amount"]
# # # # # # #         .sum()
# # # # # # #         .sort_values(ascending=False)
# # # # # # #     )

# # # # # # #     print("\n========== SALES BY CITY ==========")

# # # # # # #     print(result.round(2))


# # # # # # # # ==========================================
# # # # # # # # 9. TOP 5 PRODUCTS
# # # # # # # # ==========================================

# # # # # # # def top_products(df):
# # # # # # #     result = (
# # # # # # #         df.groupby("product_name")["total_amount"]
# # # # # # #         .sum()
# # # # # # #         .sort_values(ascending=False)
# # # # # # #         .head(5)
# # # # # # #     )

# # # # # # #     print("\n========== TOP 5 PRODUCTS ==========")

# # # # # # #     print(result.round(2))


# # # # # # # # ==========================================
# # # # # # # # 10. ORDERS BY PAYMENT METHOD
# # # # # # # # ==========================================

# # # # # # # def orders_by_payment_method(df):
# # # # # # #     result = df["payment_method"].value_counts()

# # # # # # #     print("\n========== ORDERS BY PAYMENT METHOD ==========")

# # # # # # #     print(result)


# # # # # # # # ==========================================
# # # # # # # # 11. ORDERS BY MONTH
# # # # # # # # ==========================================

# # # # # # # def orders_by_month(df):
# # # # # # #     result = (
# # # # # # #         df.groupby(df["order_date"].dt.month)
# # # # # # #         ["order_id"]
# # # # # # #         .nunique()
# # # # # # #     )

# # # # # # #     result.index.name = "Month"

# # # # # # #     print("\n========== ORDERS BY MONTH ==========")

# # # # # # #     print(result)


# # # # # # # # ==========================================
# # # # # # # # 12. SALES BY MONTH
# # # # # # # # ==========================================

# # # # # # # def sales_by_month(df):
# # # # # # #     result = (
# # # # # # #         df.groupby(df["order_date"].dt.month)
# # # # # # #         ["total_amount"]
# # # # # # #         .sum()
# # # # # # #     )

# # # # # # #     result.index.name = "Month"

# # # # # # #     print("\n========== SALES BY MONTH ==========")

# # # # # # #     print(result.round(2))


# # # # # # # # ==========================================
# # # # # # # # 13. MAIN PROGRAM
# # # # # # # # ==========================================

# # # # # # # def main():
# # # # # # #     # Step 1: Load raw data
# # # # # # #     df_raw = load_data()

# # # # # # #     # Step 2: Clean raw data
# # # # # # #     df_clean = clean_data(df_raw)

# # # # # # #     # Step 3: Save clean data
# # # # # # #     save_data(df_clean)

# # # # # # #     # Step 4: Load clean data
# # # # # # #     df_analysis = load_clean_data()

# # # # # # #     # Step 5: Perform analysis
# # # # # # #     analyze_data(df_analysis)

# # # # # # #     sales_by_status(df_analysis)

# # # # # # #     sales_by_city(df_analysis)

# # # # # # #     top_products(df_analysis)

# # # # # # #     orders_by_payment_method(df_analysis)

# # # # # # #     orders_by_month(df_analysis)

# # # # # # #     sales_by_month(df_analysis)


# # # # # # # # ==========================================
# # # # # # # # 14. PROGRAM ENTRY POINT
# # # # # # # # ==========================================

# # # # # # # if __name__ == "__main__":
# # # # # # #     main()

# # # # # # # import pandas as pd
# # # # # # # from pathlib import Path
# # # # # # # import logging


# # # # # # # # Logging configuration
# # # # # # # logging.basicConfig(
# # # # # # #     level=logging.INFO,
# # # # # # #     format="%(asctime)s - %(levelname)s - %(message)s"
# # # # # # # )

# # # # # # # logging.info("Raw data loaded successfully")


# # # # # # import pandas as pd
# # # # # # from pathlib import Path
# # # # # # import logging


# # # # # # # ==========================================
# # # # # # # 1. LOGGING CONFIGURATION
# # # # # # # ==========================================

# # # # # # logging.basicConfig(
# # # # # #     level=logging.INFO,
# # # # # #     format="%(asctime)s - %(levelname)s - %(message)s"
# # # # # # )


# # # # # # # ==========================================
# # # # # # # 2. FILE PATHS
# # # # # # # ==========================================

# # # # # # DATA_FOLDER = Path("Data")

# # # # # # RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"

# # # # # # CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"


# # # # # # # ==========================================
# # # # # # # 3. LOAD RAW DATA
# # # # # # # ==========================================

# # # # # # def load_data():
# # # # # #     logging.info("Loading raw data")

# # # # # #     df = pd.read_csv(RAW_FILE)

# # # # # #     logging.info("Raw data loaded successfully")
# # # # # #     logging.info("Raw data shape: %s", df.shape)

# # # # # #     return df


# # # # # # # ==========================================
# # # # # # # 4. CLEAN DATA
# # # # # # # ==========================================

# # # # # # def clean_data(df):
# # # # # #     logging.info("Data cleaning started")

# # # # # #     df = df.copy()

# # # # # #     logging.info("Checking missing values")

# # # # # #     print("\nMissing values before cleaning:")
# # # # # #     print(df.isnull().sum())

# # # # # #     # --------------------------------------
# # # # # #     # Fill missing numeric values
# # # # # #     # --------------------------------------

# # # # # #     numeric_columns = [
# # # # # #         "quantity",
# # # # # #         "unit_price",
# # # # # #         "discount_pct",
# # # # # #         "discount_amount",
# # # # # #         "total_amount"
# # # # # #     ]

# # # # # #     for column in numeric_columns:
# # # # # #         df[column] = pd.to_numeric(
# # # # # #             df[column],
# # # # # #             errors="coerce"
# # # # # #         )

# # # # # #         median_value = df[column].median()

# # # # # #         df[column] = df[column].fillna(median_value)

# # # # # #     # --------------------------------------
# # # # # #     # Fill missing text values
# # # # # #     # --------------------------------------

# # # # # #     text_columns = [
# # # # # #         "customer_id",
# # # # # #         "product_name",
# # # # # #         "category",
# # # # # #         "payment_method",
# # # # # #         "order_status",
# # # # # #         "city",
# # # # # #         "state"
# # # # # #     ]

# # # # # #     for column in text_columns:
# # # # # #         df[column] = df[column].fillna("Unknown")

# # # # # #     # --------------------------------------
# # # # # #     # Convert order_date to datetime
# # # # # #     # --------------------------------------

# # # # # #     df["order_date"] = pd.to_datetime(
# # # # # #         df["order_date"],
# # # # # #         errors="coerce"
# # # # # #     )

# # # # # #     invalid_dates = df["order_date"].isnull().sum()

# # # # # #     logging.info("Invalid dates found: %s", invalid_dates)

# # # # # #     # Remove rows with invalid dates
# # # # # #     df = df.dropna(subset=["order_date"])

# # # # # #     # --------------------------------------
# # # # # #     # Remove duplicate rows
# # # # # #     # --------------------------------------

# # # # # #     duplicate_count = df.duplicated().sum()

# # # # # #     logging.info("Duplicate rows found: %s", duplicate_count)

# # # # # #     df = df.drop_duplicates()

# # # # # #     # --------------------------------------
# # # # # #     # Standardize text columns
# # # # # #     # --------------------------------------

# # # # # #     for column in text_columns:
# # # # # #         df[column] = (
# # # # # #             df[column]
# # # # # #             .astype(str)
# # # # # #             .str.strip()
# # # # # #             .str.title()
# # # # # #         )

# # # # # #     # --------------------------------------
# # # # # #     # Remove invalid quantity and price
# # # # # #     # --------------------------------------

# # # # # #     invalid_rows = (
# # # # # #         (df["quantity"] <= 0)
# # # # # #         | (df["unit_price"] < 0)
# # # # # #     )

# # # # # #     logging.info(
# # # # # #         "Invalid quantity/price rows: %s",
# # # # # #         invalid_rows.sum()
# # # # # #     )

# # # # # #     df = df[~invalid_rows]

# # # # # #     # --------------------------------------
# # # # # #     # Calculate expected total amount
# # # # # #     # --------------------------------------

# # # # # #     expected_total = (
# # # # # #         df["quantity"] * df["unit_price"]
# # # # # #         - df["discount_amount"]
# # # # # #     )

# # # # # #     # --------------------------------------
# # # # # #     # Correct mismatched total amounts
# # # # # #     # --------------------------------------

# # # # # #     mismatch = (
# # # # # #         (df["total_amount"] - expected_total).abs()
# # # # # #         > 0.01
# # # # # #     )

# # # # # #     logging.info(
# # # # # #         "Incorrect total amounts found: %s",
# # # # # #         mismatch.sum()
# # # # # #     )

# # # # # #     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

# # # # # #     # --------------------------------------
# # # # # #     # Final missing value check
# # # # # #     # --------------------------------------

# # # # # #     print("\nMissing values after cleaning:")
# # # # # #     print(df.isnull().sum())

# # # # # #     logging.info("Data cleaning completed")
# # # # # #     logging.info("Cleaned data shape: %s", df.shape)

# # # # # #     return df


# # # # # # # ==========================================
# # # # # # # 5. SAVE CLEAN DATA
# # # # # # # ==========================================

# # # # # # def save_data(df):
# # # # # #     logging.info("Saving clean data")

# # # # # #     df.to_csv(CLEAN_FILE, index=False)

# # # # # #     logging.info("Clean data saved successfully")
# # # # # #     logging.info("Clean file location: %s", CLEAN_FILE)


# # # # # # # ==========================================
# # # # # # # 6. LOAD CLEAN DATA FOR ANALYSIS
# # # # # # # ==========================================

# # # # # # def load_clean_data():
# # # # # #     logging.info("Loading clean data for analysis")

# # # # # #     df = pd.read_csv(CLEAN_FILE)

# # # # # #     df["order_date"] = pd.to_datetime(
# # # # # #         df["order_date"],
# # # # # #         errors="coerce"
# # # # # #     )

# # # # # #     return df


# # # # # # # ==========================================
# # # # # # # 7. BASIC SALES METRICS
# # # # # # # ==========================================

# # # # # # def analyze_data(df):
# # # # # #     total_sales = df["total_amount"].sum()

# # # # # #     total_orders = df["order_id"].nunique()

# # # # # #     if total_orders > 0:
# # # # # #         average_order_value = total_sales / total_orders
# # # # # #     else:
# # # # # #         average_order_value = 0

# # # # # #     print("\n========== BASIC SALES METRICS ==========")

# # # # # #     print("Total sales:", round(total_sales, 2))

# # # # # #     print("Total orders:", total_orders)

# # # # # #     print(
# # # # # #         "Average order value:",
# # # # # #         round(average_order_value, 2)
# # # # # #     )


# # # # # # # ==========================================
# # # # # # # 8. SALES BY ORDER STATUS
# # # # # # # ==========================================

# # # # # # def sales_by_status(df):
# # # # # #     result = (
# # # # # #         df.groupby("order_status")["total_amount"]
# # # # # #         .sum()
# # # # # #         .sort_values(ascending=False)
# # # # # #     )

# # # # # #     print("\n========== SALES BY ORDER STATUS ==========")

# # # # # #     print(result.round(2))


# # # # # # # ==========================================
# # # # # # # 9. SALES BY CITY
# # # # # # # ==========================================

# # # # # # def sales_by_city(df):
# # # # # #     result = (
# # # # # #         df.groupby("city")["total_amount"]
# # # # # #         .sum()
# # # # # #         .sort_values(ascending=False)
# # # # # #     )

# # # # # #     print("\n========== SALES BY CITY ==========")

# # # # # #     print(result.round(2))


# # # # # # # ==========================================
# # # # # # # 10. TOP 5 PRODUCTS
# # # # # # # ==========================================

# # # # # # def top_products(df):
# # # # # #     result = (
# # # # # #         df.groupby("product_name")["total_amount"]
# # # # # #         .sum()
# # # # # #         .sort_values(ascending=False)
# # # # # #         .head(5)
# # # # # #     )

# # # # # #     print("\n========== TOP 5 PRODUCTS ==========")

# # # # # #     print(result.round(2))


# # # # # # # ==========================================
# # # # # # # 11. ORDERS BY PAYMENT METHOD
# # # # # # # ==========================================

# # # # # # def orders_by_payment_method(df):
# # # # # #     result = df["payment_method"].value_counts()

# # # # # #     print("\n========== ORDERS BY PAYMENT METHOD ==========")

# # # # # #     print(result)


# # # # # # # ==========================================
# # # # # # # 12. ORDERS BY MONTH
# # # # # # # ==========================================

# # # # # # def orders_by_month(df):
# # # # # #     result = (
# # # # # #         df.groupby(df["order_date"].dt.month)
# # # # # #         ["order_id"]
# # # # # #         .nunique()
# # # # # #     )

# # # # # #     result.index.name = "Month"

# # # # # #     print("\n========== ORDERS BY MONTH ==========")

# # # # # #     print(result)


# # # # # # # ==========================================
# # # # # # # 13. SALES BY MONTH
# # # # # # # ==========================================

# # # # # # def sales_by_month(df):
# # # # # #     result = (
# # # # # #         df.groupby(df["order_date"].dt.month)
# # # # # #         ["total_amount"]
# # # # # #         .sum()
# # # # # #     )

# # # # # #     result.index.name = "Month"

# # # # # #     print("\n========== SALES BY MONTH ==========")

# # # # # #     print(result.round(2))


# # # # # # # ==========================================
# # # # # # # 14. MAIN PROGRAM
# # # # # # # ==========================================

# # # # # # def main():
# # # # # #     logging.info("ETL pipeline started")

# # # # # #     # Step 1: Load raw data
# # # # # #     df_raw = load_data()

# # # # # #     # Step 2: Clean raw data
# # # # # #     df_clean = clean_data(df_raw)

# # # # # #     # Step 3: Save clean data
# # # # # #     save_data(df_clean)

# # # # # #     # Step 4: Load clean data
# # # # # #     df_analysis = load_clean_data()

# # # # # #     # Step 5: Perform analysis
# # # # # #     analyze_data(df_analysis)

# # # # # #     sales_by_status(df_analysis)

# # # # # #     sales_by_city(df_analysis)

# # # # # #     top_products(df_analysis)

# # # # # #     orders_by_payment_method(df_analysis)

# # # # # #     orders_by_month(df_analysis)

# # # # # #     sales_by_month(df_analysis)

# # # # # #     logging.info("ETL pipeline completed successfully")


# # # # # # # ==========================================
# # # # # # # 15. PROGRAM ENTRY POINT
# # # # # # # ==========================================

# # # # # # if __name__ == "__main__":
# # # # # #     main()



# # # # # import pandas as pd
# # # # # from pathlib import Path
# # # # # import logging


# # # # # # ==========================================
# # # # # # 1. LOGGING CONFIGURATION
# # # # # # ==========================================

# # # # # logging.basicConfig(
# # # # #     level=logging.INFO,
# # # # #     format="%(asctime)s - %(levelname)s - %(message)s"
# # # # # )


# # # # # # ==========================================
# # # # # # 2. FILE PATHS
# # # # # # ==========================================

# # # # # DATA_FOLDER = Path("Data")

# # # # # RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"

# # # # # CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"


# # # # # # ==========================================
# # # # # # 3. LOAD RAW DATA
# # # # # # ==========================================

# # # # # def load_data():
# # # # #     logging.info("Loading raw data")

# # # # #     df = pd.read_csv(RAW_FILE)

# # # # #     logging.info("Raw data loaded successfully")
# # # # #     logging.info("Raw data shape: %s", df.shape)

# # # # #     return df


# # # # # # ==========================================
# # # # # # 4. CLEAN DATA
# # # # # # ==========================================

# # # # # def clean_data(df):
# # # # #     logging.info("Data cleaning started")

# # # # #     df = df.copy()

# # # # #     print("\nMissing values before cleaning:")
# # # # #     print(df.isnull().sum())

# # # # #     # Fill missing numeric values
# # # # #     numeric_columns = [
# # # # #         "quantity",
# # # # #         "unit_price",
# # # # #         "discount_pct",
# # # # #         "discount_amount",
# # # # #         "total_amount"
# # # # #     ]

# # # # #     for column in numeric_columns:
# # # # #         df[column] = pd.to_numeric(
# # # # #             df[column],
# # # # #             errors="coerce"
# # # # #         )

# # # # #         median_value = df[column].median()

# # # # #         df[column] = df[column].fillna(median_value)

# # # # #     # Fill missing text values
# # # # #     text_columns = [
# # # # #         "customer_id",
# # # # #         "product_name",
# # # # #         "category",
# # # # #         "payment_method",
# # # # #         "order_status",
# # # # #         "city",
# # # # #         "state"
# # # # #     ]

# # # # #     for column in text_columns:
# # # # #         df[column] = df[column].fillna("Unknown")

# # # # #     # Convert order_date to datetime
# # # # #     df["order_date"] = pd.to_datetime(
# # # # #         df["order_date"],
# # # # #         errors="coerce"
# # # # #     )

# # # # #     invalid_dates = df["order_date"].isnull().sum()

# # # # #     logging.info("Invalid dates found: %s", invalid_dates)

# # # # #     # Remove invalid dates
# # # # #     df = df.dropna(subset=["order_date"])

# # # # #     # Remove duplicate rows
# # # # #     duplicate_count = df.duplicated().sum()

# # # # #     logging.info("Duplicate rows found: %s", duplicate_count)

# # # # #     df = df.drop_duplicates()

# # # # #     # Standardize text columns
# # # # #     for column in text_columns:
# # # # #         df[column] = (
# # # # #             df[column]
# # # # #             .astype(str)
# # # # #             .str.strip()
# # # # #             .str.title()
# # # # #         )

# # # # #     # Remove invalid quantity and price
# # # # #     invalid_rows = (
# # # # #         (df["quantity"] <= 0)
# # # # #         | (df["unit_price"] < 0)
# # # # #     )

# # # # #     logging.info(
# # # # #         "Invalid quantity/price rows: %s",
# # # # #         invalid_rows.sum()
# # # # #     )

# # # # #     df = df[~invalid_rows]

# # # # #     # Calculate expected total amount
# # # # #     expected_total = (
# # # # #         df["quantity"] * df["unit_price"]
# # # # #         - df["discount_amount"]
# # # # #     )

# # # # #     # Correct mismatched total amounts
# # # # #     mismatch = (
# # # # #         (df["total_amount"] - expected_total).abs()
# # # # #         > 0.01
# # # # #     )

# # # # #     logging.info(
# # # # #         "Incorrect total amounts found: %s",
# # # # #         mismatch.sum()
# # # # #     )

# # # # #     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

# # # # #     # Final missing value check
# # # # #     print("\nMissing values after cleaning:")
# # # # #     print(df.isnull().sum())

# # # # #     logging.info("Data cleaning completed")
# # # # #     logging.info("Cleaned data shape: %s", df.shape)

# # # # #     return df


# # # # # # ==========================================
# # # # # # 5. SAVE CLEAN DATA
# # # # # # ==========================================

# # # # # def save_data(df):
# # # # #     logging.info("Saving clean data")

# # # # #     df.to_csv(CLEAN_FILE, index=False)

# # # # #     logging.info("Clean data saved successfully")
# # # # #     logging.info("Clean file location: %s", CLEAN_FILE)


# # # # # # ==========================================
# # # # # # 6. LOAD CLEAN DATA FOR ANALYSIS
# # # # # # ==========================================

# # # # # def load_clean_data():
# # # # #     logging.info("Loading clean data for analysis")

# # # # #     df = pd.read_csv(CLEAN_FILE)

# # # # #     df["order_date"] = pd.to_datetime(
# # # # #         df["order_date"],
# # # # #         errors="coerce"
# # # # #     )

# # # # #     return df


# # # # # # ==========================================
# # # # # # 7. BASIC SALES METRICS
# # # # # # ==========================================

# # # # # def analyze_data(df):
# # # # #     total_sales = df["total_amount"].sum()

# # # # #     total_orders = df["order_id"].nunique()

# # # # #     if total_orders > 0:
# # # # #         average_order_value = total_sales / total_orders
# # # # #     else:
# # # # #         average_order_value = 0

# # # # #     print("\n========== BASIC SALES METRICS ==========")

# # # # #     print("Total sales:", round(total_sales, 2))
# # # # #     print("Total orders:", total_orders)

# # # # #     print(
# # # # #         "Average order value:",
# # # # #         round(average_order_value, 2)
# # # # #     )


# # # # # # ==========================================
# # # # # # 8. SALES BY ORDER STATUS
# # # # # # ==========================================

# # # # # def sales_by_status(df):
# # # # #     result = (
# # # # #         df.groupby("order_status")["total_amount"]
# # # # #         .sum()
# # # # #         .sort_values(ascending=False)
# # # # #     )

# # # # #     print("\n========== SALES BY ORDER STATUS ==========")

# # # # #     print(result.round(2))


# # # # # # ==========================================
# # # # # # 9. SALES BY CITY
# # # # # # ==========================================

# # # # # def sales_by_city(df):
# # # # #     result = (
# # # # #         df.groupby("city")["total_amount"]
# # # # #         .sum()
# # # # #         .sort_values(ascending=False)
# # # # #     )

# # # # #     print("\n========== SALES BY CITY ==========")

# # # # #     print(result.round(2))


# # # # # # ==========================================
# # # # # # 10. TOP 5 PRODUCTS
# # # # # # ==========================================

# # # # # def top_products(df):
# # # # #     result = (
# # # # #         df.groupby("product_name")["total_amount"]
# # # # #         .sum()
# # # # #         .sort_values(ascending=False)
# # # # #         .head(5)
# # # # #     )

# # # # #     print("\n========== TOP 5 PRODUCTS ==========")

# # # # #     print(result.round(2))


# # # # # # ==========================================
# # # # # # 11. ORDERS BY PAYMENT METHOD
# # # # # # ==========================================

# # # # # def orders_by_payment_method(df):
# # # # #     result = df["payment_method"].value_counts()

# # # # #     print("\n========== ORDERS BY PAYMENT METHOD ==========")

# # # # #     print(result)


# # # # # # ==========================================
# # # # # # 12. ORDERS BY MONTH
# # # # # # ==========================================

# # # # # def orders_by_month(df):
# # # # #     result = (
# # # # #         df.groupby(df["order_date"].dt.month)
# # # # #         ["order_id"]
# # # # #         .nunique()
# # # # #     )

# # # # #     result.index.name = "Month"

# # # # #     print("\n========== ORDERS BY MONTH ==========")

# # # # #     print(result)


# # # # # # ==========================================
# # # # # # 13. SALES BY MONTH
# # # # # # ==========================================

# # # # # def sales_by_month(df):
# # # # #     result = (
# # # # #         df.groupby(df["order_date"].dt.month)
# # # # #         ["total_amount"]
# # # # #         .sum()
# # # # #     )

# # # # #     result.index.name = "Month"

# # # # #     print("\n========== SALES BY MONTH ==========")

# # # # #     print(result.round(2))


# # # # # # ==========================================
# # # # # # 14. MAIN PROGRAM WITH ERROR HANDLING
# # # # # # ==========================================

# # # # # def main():
# # # # #     logging.info("ETL pipeline started")

# # # # #     try:
# # # # #         # Step 1: Load raw data
# # # # #         df_raw = load_data()

# # # # #         # Step 2: Clean raw data
# # # # #         df_clean = clean_data(df_raw)

# # # # #         # Step 3: Save clean data
# # # # #         save_data(df_clean)

# # # # #         # Step 4: Load clean data
# # # # #         df_analysis = load_clean_data()

# # # # #         # Step 5: Perform analysis
# # # # #         analyze_data(df_analysis)

# # # # #         sales_by_status(df_analysis)

# # # # #         sales_by_city(df_analysis)

# # # # #         top_products(df_analysis)

# # # # #         orders_by_payment_method(df_analysis)

# # # # #         orders_by_month(df_analysis)

# # # # #         sales_by_month(df_analysis)

# # # # #         logging.info("ETL pipeline completed successfully")

# # # # #     except FileNotFoundError:
# # # # #         logging.exception(
# # # # #             "Required file not found. Check the Data folder and filename."
# # # # #         )
# # # # #         raise

# # # # #     except Exception:
# # # # #         logging.exception(
# # # # #             "ETL pipeline failed due to an unexpected error."
# # # # #         )
# # # # #         raise


# # # # # # ==========================================
# # # # # # 15. PROGRAM ENTRY POINT
# # # # # # ==========================================

# # # # # if __name__ == "__main__":
# # # # #     main()


# # # # import pandas as pd
# # # # from pathlib import Path
# # # # import logging

# # # # logging.basicConfig(
# # # #     level=logging.INFO,
# # # #     format="%(asctime)s - %(levelname)s - %(message)s"
# # # # )

# # # # # Find the folder where this Python script is located
# # # # BASE_DIR = Path(__file__).resolve().parent

# # # # # Build file paths relative to the script's folder
# # # # DATA_FOLDER = BASE_DIR / "Data"
# # # # RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"
# # # # CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"


# # # # def load_data():
# # # #     logging.info("Loading raw data")
# # # #     df = pd.read_csv(RAW_FILE)
# # # #     logging.info("Raw data loaded successfully")
# # # #     logging.info("Raw data shape: %s", df.shape)
# # # #     return df


# # # # def clean_data(df):
# # # #     logging.info("Data cleaning started")
# # # #     df = df.copy()

# # # #     print("\nMissing values before cleaning:")
# # # #     print(df.isnull().sum())

# # # #     numeric_columns = [
# # # #         "quantity", "unit_price", "discount_pct",
# # # #         "discount_amount", "total_amount"
# # # #     ]

# # # #     for column in numeric_columns:
# # # #         df[column] = pd.to_numeric(df[column], errors="coerce")
# # # #         median_value = df[column].median()
# # # #         df[column] = df[column].fillna(median_value)

# # # #     text_columns = [
# # # #         "customer_id", "product_name", "category",
# # # #         "payment_method", "order_status", "city", "state"
# # # #     ]

# # # #     for column in text_columns:
# # # #         df[column] = df[column].fillna("Unknown")

# # # #     df["order_date"] = pd.to_datetime(
# # # #         df["order_date"],
# # # #         errors="coerce"
# # # #     )

# # # #     invalid_dates = df["order_date"].isnull().sum()
# # # #     logging.info("Invalid dates found: %s", invalid_dates)

# # # #     df = df.dropna(subset=["order_date"])

# # # #     duplicate_count = df.duplicated().sum()
# # # #     logging.info("Duplicate rows found: %s", duplicate_count)

# # # #     df = df.drop_duplicates()

# # # #     for column in text_columns:
# # # #         df[column] = (
# # # #             df[column]
# # # #             .astype(str)
# # # #             .str.strip()
# # # #             .str.title()
# # # #         )

# # # #     invalid_rows = (
# # # #         (df["quantity"] <= 0) |
# # # #         (df["unit_price"] < 0)
# # # #     )

# # # #     logging.info(
# # # #         "Invalid quantity/price rows: %s",
# # # #         invalid_rows.sum()
# # # #     )

# # # #     df = df[~invalid_rows]

# # # #     expected_total = (
# # # #         df["quantity"] * df["unit_price"]
# # # #         - df["discount_amount"]
# # # #     )

# # # #     mismatch = (
# # # #         (df["total_amount"] - expected_total).abs() > 0.01
# # # #     )

# # # #     logging.info(
# # # #         "Incorrect total amounts found: %s",
# # # #         mismatch.sum()
# # # #     )

# # # #     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

# # # #     print("\nMissing values after cleaning:")
# # # #     print(df.isnull().sum())

# # # #     logging.info("Data cleaning completed")
# # # #     logging.info("Cleaned data shape: %s", df.shape)

# # # #     return df


# # # # def save_data(df):
# # # #     logging.info("Saving clean data")
# # # #     df.to_csv(CLEAN_FILE, index=False)
# # # #     logging.info("Clean data saved successfully")
# # # #     logging.info("Clean file location: %s", CLEAN_FILE)


# # # # def load_clean_data():
# # # #     logging.info("Loading clean data for analysis")

# # # #     df = pd.read_csv(CLEAN_FILE)

# # # #     df["order_date"] = pd.to_datetime(
# # # #         df["order_date"],
# # # #         errors="coerce"
# # # #     )

# # # #     return df


# # # # def analyze_data(df):
# # # #     total_sales = df["total_amount"].sum()
# # # #     total_orders = df["order_id"].nunique()

# # # #     if total_orders > 0:
# # # #         average_order_value = total_sales / total_orders
# # # #     else:
# # # #         average_order_value = 0

# # # #     print("\n========== BASIC SALES METRICS ==========")
# # # #     print("Total sales:", round(total_sales, 2))
# # # #     print("Total orders:", total_orders)
# # # #     print("Average order value:", round(average_order_value, 2))


# # # # def sales_by_status(df):
# # # #     result = (
# # # #         df.groupby("order_status")["total_amount"]
# # # #         .sum()
# # # #         .sort_values(ascending=False)
# # # #     )

# # # #     print("\n========== SALES BY ORDER STATUS ==========")
# # # #     print(result.round(2))


# # # # def sales_by_city(df):
# # # #     result = (
# # # #         df.groupby("city")["total_amount"]
# # # #         .sum()
# # # #         .sort_values(ascending=False)
# # # #     )

# # # #     print("\n========== SALES BY CITY ==========")
# # # #     print(result.round(2))


# # # # def top_products(df):
# # # #     result = (
# # # #         df.groupby("product_name")["total_amount"]
# # # #         .sum()
# # # #         .sort_values(ascending=False)
# # # #         .head(5)
# # # #     )

# # # #     print("\n========== TOP 5 PRODUCTS ==========")
# # # #     print(result.round(2))


# # # # def orders_by_payment_method(df):
# # # #     result = df["payment_method"].value_counts()

# # # #     print("\n========== ORDERS BY PAYMENT METHOD ==========")
# # # #     print(result)


# # # # def orders_by_month(df):
# # # #     result = (
# # # #         df.groupby(df["order_date"].dt.month)["order_id"]
# # # #         .nunique()
# # # #     )

# # # #     result.index.name = "Month"

# # # #     print("\n========== ORDERS BY MONTH ==========")
# # # #     print(result)


# # # # def sales_by_month(df):
# # # #     result = (
# # # #         df.groupby(df["order_date"].dt.month)["total_amount"]
# # # #         .sum()
# # # #     )

# # # #     result.index.name = "Month"

# # # #     print("\n========== SALES BY MONTH ==========")
# # # #     print(result.round(2))


# # # # def main():
# # # #     logging.info("ETL pipeline started")

# # # #     try:
# # # #         df_raw = load_data()
# # # #         df_clean = clean_data(df_raw)

# # # #         save_data(df_clean)

# # # #         df_analysis = load_clean_data()

# # # #         analyze_data(df_analysis)
# # # #         sales_by_status(df_analysis)
# # # #         sales_by_city(df_analysis)
# # # #         top_products(df_analysis)
# # # #         orders_by_payment_method(df_analysis)
# # # #         orders_by_month(df_analysis)
# # # #         sales_by_month(df_analysis)

# # # #         logging.info("ETL pipeline completed successfully")

# # # #     except FileNotFoundError:
# # # #         logging.exception(
# # # #             "Required file not found. Check the Data folder and filename."
# # # #         )
# # # #         raise

# # # #     except Exception:
# # # #         logging.exception(
# # # #             "ETL pipeline failed due to an unexpected error."
# # # #         )
# # # #         raise


# # # # if __name__ == "__main__":
# # # #     main()



# # # import pandas as pd
# # # from pathlib import Path
# # # import logging

# # # # Find the folder where this Python script is located
# # # BASE_DIR = Path(__file__).resolve().parent

# # # # Build file paths
# # # DATA_FOLDER = BASE_DIR / "Data"
# # # RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"
# # # CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"
# # # LOG_FILE = BASE_DIR / "etl_pipeline.log"

# # # # Configure logging to terminal and file
# # # logging.basicConfig(
# # #     level=logging.INFO,
# # #     format="%(asctime)s - %(levelname)s - %(message)s",
# # #     handlers=[
# # #         logging.StreamHandler(),
# # #         logging.FileHandler(LOG_FILE, encoding="utf-8")
# # #     ]
# # # )


# # # def load_data():
# # #     logging.info("Loading raw data")

# # #     df = pd.read_csv(RAW_FILE)

# # #     logging.info("Raw data loaded successfully")
# # #     logging.info("Raw data shape: %s", df.shape)

# # #     return df


# # # def clean_data(df):
# # #     logging.info("Data cleaning started")

# # #     df = df.copy()

# # #     print("\nMissing values before cleaning:")
# # #     print(df.isnull().sum())

# # #     numeric_columns = [
# # #         "quantity",
# # #         "unit_price",
# # #         "discount_pct",
# # #         "discount_amount",
# # #         "total_amount"
# # #     ]

# # #     for column in numeric_columns:
# # #         df[column] = pd.to_numeric(
# # #             df[column],
# # #             errors="coerce"
# # #         )

# # #         median_value = df[column].median()

# # #         df[column] = df[column].fillna(median_value)

# # #     text_columns = [
# # #         "customer_id",
# # #         "product_name",
# # #         "category",
# # #         "payment_method",
# # #         "order_status",
# # #         "city",
# # #         "state"
# # #     ]

# # #     for column in text_columns:
# # #         df[column] = df[column].fillna("Unknown")

# # #     df["order_date"] = pd.to_datetime(
# # #         df["order_date"],
# # #         errors="coerce"
# # #     )

# # #     invalid_dates = df["order_date"].isnull().sum()

# # #     logging.info("Invalid dates found: %s", invalid_dates)

# # #     df = df.dropna(subset=["order_date"])

# # #     duplicate_count = df.duplicated().sum()

# # #     logging.info("Duplicate rows found: %s", duplicate_count)

# # #     df = df.drop_duplicates()

# # #     for column in text_columns:
# # #         df[column] = (
# # #             df[column]
# # #             .astype(str)
# # #             .str.strip()
# # #             .str.title()
# # #         )

# # #     invalid_rows = (
# # #         (df["quantity"] <= 0) |
# # #         (df["unit_price"] < 0)
# # #     )

# # #     logging.info(
# # #         "Invalid quantity/price rows: %s",
# # #         invalid_rows.sum()
# # #     )

# # #     df = df[~invalid_rows]

# # #     expected_total = (
# # #         df["quantity"] * df["unit_price"]
# # #         - df["discount_amount"]
# # #     )

# # #     mismatch = (
# # #         (df["total_amount"] - expected_total).abs() > 0.01
# # #     )

# # #     logging.info(
# # #         "Incorrect total amounts found: %s",
# # #         mismatch.sum()
# # #     )

# # #     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

# # #     print("\nMissing values after cleaning:")
# # #     print(df.isnull().sum())

# # #     logging.info("Data cleaning completed")
# # #     logging.info("Cleaned data shape: %s", df.shape)

# # #     return df


# # # def save_data(df):
# # #     logging.info("Saving clean data")

# # #     df.to_csv(CLEAN_FILE, index=False)

# # #     logging.info("Clean data saved successfully")
# # #     logging.info("Clean file location: %s", CLEAN_FILE)


# # # def load_clean_data():
# # #     logging.info("Loading clean data for analysis")

# # #     df = pd.read_csv(CLEAN_FILE)

# # #     df["order_date"] = pd.to_datetime(
# # #         df["order_date"],
# # #         errors="coerce"
# # #     )

# # #     return df


# # # def analyze_data(df):
# # #     total_sales = df["total_amount"].sum()
# # #     total_orders = df["order_id"].nunique()

# # #     if total_orders > 0:
# # #         average_order_value = total_sales / total_orders
# # #     else:
# # #         average_order_value = 0

# # #     print("\n========== BASIC SALES METRICS ==========")
# # #     print("Total sales:", round(total_sales, 2))
# # #     print("Total orders:", total_orders)
# # #     print("Average order value:", round(average_order_value, 2))


# # # def sales_by_status(df):
# # #     result = (
# # #         df.groupby("order_status")["total_amount"]
# # #         .sum()
# # #         .sort_values(ascending=False)
# # #     )

# # #     print("\n========== SALES BY ORDER STATUS ==========")
# # #     print(result.round(2))


# # # def sales_by_city(df):
# # #     result = (
# # #         df.groupby("city")["total_amount"]
# # #         .sum()
# # #         .sort_values(ascending=False)
# # #     )

# # #     print("\n========== SALES BY CITY ==========")
# # #     print(result.round(2))


# # # def top_products(df):
# # #     result = (
# # #         df.groupby("product_name")["total_amount"]
# # #         .sum()
# # #         .sort_values(ascending=False)
# # #         .head(5)
# # #     )

# # #     print("\n========== TOP 5 PRODUCTS ==========")
# # #     print(result.round(2))


# # # def orders_by_payment_method(df):
# # #     result = df["payment_method"].value_counts()

# # #     print("\n========== ORDERS BY PAYMENT METHOD ==========")
# # #     print(result)


# # # def orders_by_month(df):
# # #     result = (
# # #         df.groupby(df["order_date"].dt.month)["order_id"]
# # #         .nunique()
# # #     )

# # #     result.index.name = "Month"

# # #     print("\n========== ORDERS BY MONTH ==========")
# # #     print(result)


# # # def sales_by_month(df):
# # #     result = (
# # #         df.groupby(df["order_date"].dt.month)["total_amount"]
# # #         .sum()
# # #     )

# # #     result.index.name = "Month"

# # #     print("\n========== SALES BY MONTH ==========")
# # #     print(result.round(2))


# # # def main():
# # #     logging.info("ETL pipeline started")

# # #     try:
# # #         df_raw = load_data()

# # #         df_clean = clean_data(df_raw)

# # #         save_data(df_clean)

# # #         df_analysis = load_clean_data()

# # #         analyze_data(df_analysis)
# # #         sales_by_status(df_analysis)
# # #         sales_by_city(df_analysis)
# # #         top_products(df_analysis)
# # #         orders_by_payment_method(df_analysis)
# # #         orders_by_month(df_analysis)
# # #         sales_by_month(df_analysis)

# # #         logging.info("ETL pipeline completed successfully")

# # #     except FileNotFoundError:
# # #         logging.exception(
# # #             "Required file not found. Check the Data folder and filename."
# # #         )
# # #         raise

# # #     except Exception:
# # #         logging.exception(
# # #             "ETL pipeline failed due to an unexpected error."
# # #         )
# # #         raise


# # # if __name__ == "__main__":
# # #     main()



# # import pandas as pd
# # from pathlib import Path
# # import logging
# # from datetime import datetime

# # # Find the folder where this Python script is located
# # BASE_DIR = Path(__file__).resolve().parent

# # # Build file paths
# # DATA_FOLDER = BASE_DIR / "Data"
# # RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"
# # CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"

# # # Create a timestamp for this pipeline run
# # run_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# # # Create a unique log filename for this run
# # LOG_FILE = BASE_DIR / f"etl_pipeline_{run_timestamp}.log"

# # # Configure logging to terminal and this run's log file
# # logging.basicConfig(
# #     level=logging.INFO,
# #     format="%(asctime)s - %(levelname)s - %(message)s",
# #     handlers=[
# #         logging.StreamHandler(),
# #         logging.FileHandler(LOG_FILE, encoding="utf-8")
# #     ]
# # )


# # def load_data():
# #     logging.info("Loading raw data")

# #     df = pd.read_csv(RAW_FILE)

# #     logging.info("Raw data loaded successfully")
# #     logging.info("Raw data shape: %s", df.shape)

# #     return df


# # def clean_data(df):
# #     logging.info("Data cleaning started")

# #     df = df.copy()

# #     print("\nMissing values before cleaning:")
# #     print(df.isnull().sum())

# #     numeric_columns = [
# #         "quantity",
# #         "unit_price",
# #         "discount_pct",
# #         "discount_amount",
# #         "total_amount"
# #     ]

# #     for column in numeric_columns:
# #         df[column] = pd.to_numeric(
# #             df[column],
# #             errors="coerce"
# #         )

# #         median_value = df[column].median()

# #         df[column] = df[column].fillna(median_value)

# #     text_columns = [
# #         "customer_id",
# #         "product_name",
# #         "category",
# #         "payment_method",
# #         "order_status",
# #         "city",
# #         "state"
# #     ]

# #     for column in text_columns:
# #         df[column] = df[column].fillna("Unknown")

# #     df["order_date"] = pd.to_datetime(
# #         df["order_date"],
# #         errors="coerce"
# #     )

# #     invalid_dates = df["order_date"].isnull().sum()

# #     logging.info("Invalid dates found: %s", invalid_dates)

# #     df = df.dropna(subset=["order_date"])

# #     duplicate_count = df.duplicated().sum()

# #     logging.info("Duplicate rows found: %s", duplicate_count)

# #     df = df.drop_duplicates()

# #     for column in text_columns:
# #         df[column] = (
# #             df[column]
# #             .astype(str)
# #             .str.strip()
# #             .str.title()
# #         )

# #     invalid_rows = (
# #         (df["quantity"] <= 0) |
# #         (df["unit_price"] < 0)
# #     )

# #     logging.info(
# #         "Invalid quantity/price rows: %s",
# #         invalid_rows.sum()
# #     )

# #     df = df[~invalid_rows]

# #     expected_total = (
# #         df["quantity"] * df["unit_price"]
# #         - df["discount_amount"]
# #     )

# #     mismatch = (
# #         (df["total_amount"] - expected_total).abs() > 0.01
# #     )

# #     logging.info(
# #         "Incorrect total amounts found: %s",
# #         mismatch.sum()
# #     )

# #     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

# #     print("\nMissing values after cleaning:")
# #     print(df.isnull().sum())

# #     logging.info("Data cleaning completed")
# #     logging.info("Cleaned data shape: %s", df.shape)

# #     return df


# # def save_data(df):
# #     logging.info("Saving clean data")

# #     df.to_csv(CLEAN_FILE, index=False)

# #     logging.info("Clean data saved successfully")
# #     logging.info("Clean file location: %s", CLEAN_FILE)


# # def load_clean_data():
# #     logging.info("Loading clean data for analysis")

# #     df = pd.read_csv(CLEAN_FILE)

# #     df["order_date"] = pd.to_datetime(
# #         df["order_date"],
# #         errors="coerce"
# #     )

# #     return df


# # def analyze_data(df):
# #     total_sales = df["total_amount"].sum()
# #     total_orders = df["order_id"].nunique()

# #     if total_orders > 0:
# #         average_order_value = total_sales / total_orders
# #     else:
# #         average_order_value = 0

# #     print("\n========== BASIC SALES METRICS ==========")
# #     print("Total sales:", round(total_sales, 2))
# #     print("Total orders:", total_orders)
# #     print("Average order value:", round(average_order_value, 2))


# # def sales_by_status(df):
# #     result = (
# #         df.groupby("order_status")["total_amount"]
# #         .sum()
# #         .sort_values(ascending=False)
# #     )

# #     print("\n========== SALES BY ORDER STATUS ==========")
# #     print(result.round(2))


# # def sales_by_city(df):
# #     result = (
# #         df.groupby("city")["total_amount"]
# #         .sum()
# #         .sort_values(ascending=False)
# #     )

# #     print("\n========== SALES BY CITY ==========")
# #     print(result.round(2))


# # def top_products(df):
# #     result = (
# #         df.groupby("product_name")["total_amount"]
# #         .sum()
# #         .sort_values(ascending=False)
# #         .head(5)
# #     )

# #     print("\n========== TOP 5 PRODUCTS ==========")
# #     print(result.round(2))


# # def orders_by_payment_method(df):
# #     result = df["payment_method"].value_counts()

# #     print("\n========== ORDERS BY PAYMENT METHOD ==========")
# #     print(result)


# # def orders_by_month(df):
# #     result = (
# #         df.groupby(df["order_date"].dt.month)["order_id"]
# #         .nunique()
# #     )

# #     result.index.name = "Month"

# #     print("\n========== ORDERS BY MONTH ==========")
# #     print(result)


# # def sales_by_month(df):
# #     result = (
# #         df.groupby(df["order_date"].dt.month)["total_amount"]
# #         .sum()
# #     )

# #     result.index.name = "Month"

# #     print("\n========== SALES BY MONTH ==========")
# #     print(result.round(2))


# # def main():
# #     logging.info("ETL pipeline started")
# #     logging.info("Log file for this run: %s", LOG_FILE)

# #     try:
# #         df_raw = load_data()

# #         df_clean = clean_data(df_raw)

# #         save_data(df_clean)

# #         df_analysis = load_clean_data()

# #         analyze_data(df_analysis)
# #         sales_by_status(df_analysis)
# #         sales_by_city(df_analysis)
# #         top_products(df_analysis)
# #         orders_by_payment_method(df_analysis)
# #         orders_by_month(df_analysis)
# #         sales_by_month(df_analysis)

# #         logging.info("ETL pipeline completed successfully")

# #     except FileNotFoundError:
# #         logging.exception(
# #             "Required file not found. Check the Data folder and filename."
# #         )
# #         raise

# #     except Exception:
# #         logging.exception(
# #             "ETL pipeline failed due to an unexpected error."
# #         )
# #         raise


# # if __name__ == "__main__":
# #     main()


# import pandas as pd
# from pathlib import Path
# import logging
# from datetime import datetime

# # Find the folder where this Python script is located
# BASE_DIR = Path(__file__).resolve().parent

# # Build file paths
# DATA_FOLDER = BASE_DIR / "Data"
# RAW_FILE = DATA_FOLDER / "ecommerce_orders_raw_dirty.csv"
# CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"
# REPORT_FILE = BASE_DIR / "sales_summary.txt"

# # Create a timestamp for this pipeline run
# run_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# # Create a separate log file for this run
# LOG_FILE = BASE_DIR / f"etl_pipeline_{run_timestamp}.log"

# # Configure logging to terminal and file
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
#     handlers=[
#         logging.StreamHandler(),
#         logging.FileHandler(LOG_FILE, encoding="utf-8")
#     ]
# )


# def load_data():
#     logging.info("Loading raw data")

#     df = pd.read_csv(RAW_FILE)

#     logging.info("Raw data loaded successfully")
#     logging.info("Raw data shape: %s", df.shape)

#     return df


# def clean_data(df):
#     logging.info("Data cleaning started")

#     df = df.copy()

#     print("\nMissing values before cleaning:")
#     print(df.isnull().sum())

#     numeric_columns = [
#         "quantity",
#         "unit_price",
#         "discount_pct",
#         "discount_amount",
#         "total_amount"
#     ]

#     for column in numeric_columns:
#         df[column] = pd.to_numeric(
#             df[column],
#             errors="coerce"
#         )

#         median_value = df[column].median()
#         df[column] = df[column].fillna(median_value)

#     text_columns = [
#         "customer_id",
#         "product_name",
#         "category",
#         "payment_method",
#         "order_status",
#         "city",
#         "state"
#     ]

#     for column in text_columns:
#         df[column] = df[column].fillna("Unknown")

#     df["order_date"] = pd.to_datetime(
#         df["order_date"],
#         errors="coerce"
#     )

#     invalid_dates = df["order_date"].isnull().sum()

#     logging.info("Invalid dates found: %s", invalid_dates)

#     df = df.dropna(subset=["order_date"])

#     duplicate_count = df.duplicated().sum()

#     logging.info("Duplicate rows found: %s", duplicate_count)

#     df = df.drop_duplicates()

#     for column in text_columns:
#         df[column] = (
#             df[column]
#             .astype(str)
#             .str.strip()
#             .str.title()
#         )

#     invalid_rows = (
#         (df["quantity"] <= 0) |
#         (df["unit_price"] < 0)
#     )

#     logging.info(
#         "Invalid quantity/price rows: %s",
#         invalid_rows.sum()
#     )

#     df = df[~invalid_rows]

#     expected_total = (
#         df["quantity"] * df["unit_price"]
#         - df["discount_amount"]
#     )

#     mismatch = (
#         (df["total_amount"] - expected_total).abs() > 0.01
#     )

#     logging.info(
#         "Incorrect total amounts found: %s",
#         mismatch.sum()
#     )

#     df.loc[mismatch, "total_amount"] = expected_total[mismatch]

#     print("\nMissing values after cleaning:")
#     print(df.isnull().sum())

#     logging.info("Data cleaning completed")
#     logging.info("Cleaned data shape: %s", df.shape)

#     return df


# def save_data(df):
#     logging.info("Saving clean data")

#     df.to_csv(CLEAN_FILE, index=False)

#     logging.info("Clean data saved successfully")
#     logging.info("Clean file location: %s", CLEAN_FILE)


# def load_clean_data():
#     logging.info("Loading clean data for analysis")

#     df = pd.read_csv(CLEAN_FILE)

#     df["order_date"] = pd.to_datetime(
#         df["order_date"],
#         errors="coerce"
#     )

#     return df


# def analyze_data(df):
#     total_sales = df["total_amount"].sum()
#     total_orders = df["order_id"].nunique()

#     if total_orders > 0:
#         average_order_value = total_sales / total_orders
#     else:
#         average_order_value = 0

#     print("\n========== BASIC SALES METRICS ==========")
#     print("Total sales:", round(total_sales, 2))
#     print("Total orders:", total_orders)
#     print("Average order value:", round(average_order_value, 2))


# def sales_by_status(df):
#     result = (
#         df.groupby("order_status")["total_amount"]
#         .sum()
#         .sort_values(ascending=False)
#     )

#     print("\n========== SALES BY ORDER STATUS ==========")
#     print(result.round(2))


# def sales_by_city(df):
#     result = (
#         df.groupby("city")["total_amount"]
#         .sum()
#         .sort_values(ascending=False)
#     )

#     print("\n========== SALES BY CITY ==========")
#     print(result.round(2))


# def top_products(df):
#     result = (
#         df.groupby("product_name")["total_amount"]
#         .sum()
#         .sort_values(ascending=False)
#         .head(5)
#     )

#     print("\n========== TOP 5 PRODUCTS ==========")
#     print(result.round(2))


# def orders_by_payment_method(df):
#     result = df["payment_method"].value_counts()

#     print("\n========== ORDERS BY PAYMENT METHOD ==========")
#     print(result)


# def orders_by_month(df):
#     result = (
#         df.groupby(df["order_date"].dt.month)["order_id"]
#         .nunique()
#     )

#     result.index.name = "Month"

#     print("\n========== ORDERS BY MONTH ==========")
#     print(result)


# def sales_by_month(df):
#     result = (
#         df.groupby(df["order_date"].dt.month)["total_amount"]
#         .sum()
#     )

#     result.index.name = "Month"

#     print("\n========== SALES BY MONTH ==========")
#     print(result.round(2))


# def create_report(df):
#     logging.info("Creating sales summary report")

#     total_sales = df["total_amount"].sum()
#     total_orders = df["order_id"].nunique()

#     if total_orders > 0:
#         average_order_value = total_sales / total_orders
#     else:
#         average_order_value = 0

#     status_sales = (
#         df.groupby("order_status")["total_amount"]
#         .sum()
#         .sort_values(ascending=False)
#     )

#     city_sales = (
#         df.groupby("city")["total_amount"]
#         .sum()
#         .sort_values(ascending=False)
#     )

#     product_sales = (
#         df.groupby("product_name")["total_amount"]
#         .sum()
#         .sort_values(ascending=False)
#         .head(5)
#     )

#     payment_counts = df["payment_method"].value_counts()

#     monthly_orders = (
#         df.groupby(df["order_date"].dt.month)["order_id"]
#         .nunique()
#     )

#     monthly_sales = (
#         df.groupby(df["order_date"].dt.month)["total_amount"]
#         .sum()
#     )

#     report_lines = [
#         "========== ETL SALES SUMMARY REPORT ==========",
#         f"Report generated: {datetime.now()}",
#         "",
#         "========== BASIC SALES METRICS ==========",
#         f"Total sales: {total_sales:.2f}",
#         f"Total orders: {total_orders}",
#         f"Average order value: {average_order_value:.2f}",
#         "",
#         "========== SALES BY ORDER STATUS ==========",
#         status_sales.round(2).to_string(),
#         "",
#         "========== SALES BY CITY ==========",
#         city_sales.round(2).to_string(),
#         "",
#         "========== TOP 5 PRODUCTS ==========",
#         product_sales.round(2).to_string(),
#         "",
#         "========== ORDERS BY PAYMENT METHOD ==========",
#         payment_counts.to_string(),
#         "",
#         "========== ORDERS BY MONTH ==========",
#         monthly_orders.to_string(),
#         "",
#         "========== SALES BY MONTH ==========",
#         monthly_sales.round(2).to_string(),
#         "",
#         "========== END OF REPORT =========="
#     ]

#     report_text = "\n".join(report_lines)

#     with open(REPORT_FILE, "w", encoding="utf-8") as file:
#         file.write(report_text)

#     logging.info("Sales summary report created successfully")
#     logging.info("Report file location: %s", REPORT_FILE)


# def main():
#     logging.info("ETL pipeline started")
#     logging.info("Log file for this run: %s", LOG_FILE)

#     try:
#         df_raw = load_data()

#         df_clean = clean_data(df_raw)

#         save_data(df_clean)

#         df_analysis = load_clean_data()

#         analyze_data(df_analysis)
#         sales_by_status(df_analysis)
#         sales_by_city(df_analysis)
#         top_products(df_analysis)
#         orders_by_payment_method(df_analysis)
#         orders_by_month(df_analysis)
#         sales_by_month(df_analysis)

#         create_report(df_analysis)

#         logging.info("ETL pipeline completed successfully")

#     except FileNotFoundError:
#         logging.exception(
#             "Required file not found. Check the Data folder and filename."
#         )
#         raise

#     except Exception:
#         logging.exception(
#             "ETL pipeline failed due to an unexpected error."
#         )
#         raise


# if __name__ == "__main__":
#     main()


import pandas as pd
from pathlib import Path
import logging
from datetime import datetime

# Import loading and cleaning functions from our new module
from data_processing import load_data, clean_data
from visualizations import create_visualizations

# Find the folder where this script is located
BASE_DIR = Path(__file__).resolve().parent

# File paths
DATA_FOLDER = BASE_DIR / "Data"
CLEAN_FILE = DATA_FOLDER / "ecommerce_orders_clean.csv"
REPORT_FILE = BASE_DIR / "sales_summary.txt"

# Create timestamp for this pipeline run
run_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Create a separate log file for this run
LOG_FILE = BASE_DIR / f"etl_pipeline_{run_timestamp}.log"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(LOG_FILE, encoding="utf-8")
    ]
)


def save_data(df):
    logging.info("Saving clean data")

    df.to_csv(CLEAN_FILE, index=False)

    logging.info("Clean data saved successfully")
    logging.info("Clean file location: %s", CLEAN_FILE)


def load_clean_data():
    logging.info("Loading clean data for analysis")

    df = pd.read_csv(CLEAN_FILE)

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    return df


def analyze_data(df):
    total_sales = df["total_amount"].sum()
    total_orders = df["order_id"].nunique()

    if total_orders > 0:
        average_order_value = total_sales / total_orders
    else:
        average_order_value = 0

    print("\n========== BASIC SALES METRICS ==========")
    print("Total sales:", round(total_sales, 2))
    print("Total orders:", total_orders)
    print("Average order value:", round(average_order_value, 2))


def sales_by_status(df):
    result = (
        df.groupby("order_status")["total_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n========== SALES BY ORDER STATUS ==========")
    print(result.round(2))


def sales_by_city(df):
    result = (
        df.groupby("city")["total_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n========== SALES BY CITY ==========")
    print(result.round(2))


def top_products(df):
    result = (
        df.groupby("product_name")["total_amount"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print("\n========== TOP 5 PRODUCTS ==========")
    print(result.round(2))


def orders_by_payment_method(df):
    result = df["payment_method"].value_counts()

    print("\n========== ORDERS BY PAYMENT METHOD ==========")
    print(result)


def orders_by_month(df):
    result = (
        df.groupby(df["order_date"].dt.month)["order_id"]
        .nunique()
    )

    result.index.name = "Month"

    print("\n========== ORDERS BY MONTH ==========")
    print(result)


def sales_by_month(df):
    result = (
        df.groupby(df["order_date"].dt.month)["total_amount"]
        .sum()
    )

    result.index.name = "Month"

    print("\n========== SALES BY MONTH ==========")
    print(result.round(2))


def create_report(df):
    logging.info("Creating sales summary report")

    total_sales = df["total_amount"].sum()
    total_orders = df["order_id"].nunique()

    if total_orders > 0:
        average_order_value = total_sales / total_orders
    else:
        average_order_value = 0

    status_sales = (
        df.groupby("order_status")["total_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    city_sales = (
        df.groupby("city")["total_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    product_sales = (
        df.groupby("product_name")["total_amount"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    payment_counts = df["payment_method"].value_counts()

    monthly_orders = (
        df.groupby(df["order_date"].dt.month)["order_id"]
        .nunique()
    )

    monthly_sales = (
        df.groupby(df["order_date"].dt.month)["total_amount"]
        .sum()
    )

    report_lines = [
        "========== ETL SALES SUMMARY REPORT ==========",
        f"Report generated: {datetime.now()}",
        "",
        "========== BASIC SALES METRICS ==========",
        f"Total sales: {total_sales:.2f}",
        f"Total orders: {total_orders}",
        f"Average order value: {average_order_value:.2f}",
        "",
        "========== SALES BY ORDER STATUS ==========",
        status_sales.round(2).to_string(),
        "",
        "========== SALES BY CITY ==========",
        city_sales.round(2).to_string(),
        "",
        "========== TOP 5 PRODUCTS ==========",
        product_sales.round(2).to_string(),
        "",
        "========== ORDERS BY PAYMENT METHOD ==========",
        payment_counts.to_string(),
        "",
        "========== ORDERS BY MONTH ==========",
        monthly_orders.to_string(),
        "",
        "========== SALES BY MONTH ==========",
        monthly_sales.round(2).to_string(),
        "",
        "========== END OF REPORT =========="
    ]

    report_text = "\n".join(report_lines)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report_text)

    logging.info("Sales summary report created successfully")
    logging.info("Report file location: %s", REPORT_FILE)


def main():
    logging.info("ETL pipeline started")
    logging.info("Log file for this run: %s", LOG_FILE)

    try:
        # Step 1: Load raw data
        df_raw = load_data()

        # Step 2: Clean raw data
        df_clean = clean_data(df_raw)

        # Step 3: Save clean data
        save_data(df_clean)

        # Step 4: Load clean data for analysis
        df_analysis = load_clean_data()

        # Step 5: Analyze data
        analyze_data(df_analysis)
        sales_by_status(df_analysis)
        sales_by_city(df_analysis)
        top_products(df_analysis)
        orders_by_payment_method(df_analysis)
        orders_by_month(df_analysis)
        sales_by_month(df_analysis)

        # Step 6: Create report
        create_report(df_analysis)

        # Step 7: Create charts from the saved clean data
        create_visualizations()

        logging.info("ETL pipeline completed successfully")

    except FileNotFoundError:
        logging.exception(
            "Required file not found. Check the Data folder and filename."
        )
        raise

    except Exception:
        logging.exception(
            "ETL pipeline failed due to an unexpected error."
        )
        raise


if __name__ == "__main__":
    main()
