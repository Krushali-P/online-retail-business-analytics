
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "cleaned" / "online_retail_cleaned.csv"

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

# Convert invoice date to datetime
df["invoicedate"] = pd.to_datetime(df["invoicedate"])

# Basic dataset information
print("\n--- DATASET OVERVIEW ---")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- TRANSACTION TYPES ---")
print(df["transaction_type"].value_counts())

print("\n--- SALES SUMMARY ---")
sales = df[df["transaction_type"] == "Sale"]
print(sales[["quantity", "unitprice", "sales_amount"]].describe())

print("\n--- CANCELLATION SUMMARY ---")
cancellations = df[df["transaction_type"] == "Cancellation"]
print(cancellations[["quantity", "unitprice", "sales_amount"]].describe())


# ==========================================
# BUSINESS PERFORMANCE VALIDATION
# ==========================================

sales = df[df["transaction_type"] == "Sale"].copy()

cancellations = df[
    df["transaction_type"] == "Cancellation"
].copy()

# Remove blank customer IDs
sales_with_customers = sales.dropna(subset=["customerid"])

# Calculate KPIs
total_revenue = sales["sales_amount"].sum()

total_orders = sales["invoiceno"].nunique()

total_customers = sales_with_customers["customerid"].nunique()

cancellation_value = cancellations["sales_amount"].abs().sum()

print("\n========== VALIDATION RESULTS ==========")

print("Dataset rows:", len(df))
print("Sale rows:", len(sales))
print("Cancellation rows:", len(cancellations))

print(f"Total Revenue: £{total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Cancellation Value: £{cancellation_value:,.2f}")

print("\nTransaction types:")
print(df["transaction_type"].value_counts(dropna=False))

# ==========================================
# PYTHON BUSINESS VISUALIZATIONS
# ==========================================

from pathlib import Path

# Create images folder if it does not exist
IMAGE_DIR = PROJECT_DIR / "images"
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

#set chart style
sns.set_theme(style ="whitegrid")

# 1. Monthly Revenue Trend
plt.figure(figsize=(12,6))

monthly_revenue_plot = (
    sales.assign(month=sales["invoicedate"].dt.to_period("M").dt.to_timestamp())
    .groupby("month")["sales_amount"]
    .sum()
    .sort_index()
)

sns.lineplot(
    x=monthly_revenue_plot.index,
    y=monthly_revenue_plot.values,
    marker="o"
)

plt.title("Monthly Revenue Trend", fontsize=16, weight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "01_monthly_revenue_trend.png", dpi=300)
plt.show()
plt.close()

# 2. Top 10 Products by Revenue
plt.figure(figsize=(12, 6))

top_products_plot = (
    sales.groupby("stockcode")["sales_amount"]
    .sum()
    .nlargest(10)
    .sort_values()
)

sns.barplot(
    x=top_products_plot.values,
    y=top_products_plot.index.astype(str)
)

plt.title("Top 10 Products by Revenue", fontsize=16, weight="bold")
plt.xlabel("Revenue (£)")
plt.ylabel("Stock Code")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "02_top_10_products.png", dpi=300)
plt.show()
plt.close()

# 3. Top 10 Countries by Revenue
plt.figure(figsize=(12, 6))

top_countries_plot = (
    sales.groupby("country")["sales_amount"]
    .sum()
    .nlargest(10)
    .sort_values()
)

sns.barplot(
    x=top_countries_plot.values,
    y=top_countries_plot.index
)

plt.title("Top 10 Countries by Revenue", fontsize=16, weight="bold")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "03_top_10_countries.png", dpi=300)
plt.show()
plt.close()

# 4. Top 10 Customers by Revenue
plt.figure(figsize=(12, 6))

top_customers_plot = (
    sales.dropna(subset=["customerid"])
    .groupby("customerid")["sales_amount"]
    .sum()
    .nlargest(10)
    .sort_values()
)

sns.barplot(
    x=top_customers_plot.values,
    y=top_customers_plot.index.astype(str)
)

plt.title("Top 10 Customers by Revenue", fontsize=16, weight="bold")
plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "04_top_10_customers.png", dpi=300)
plt.show()
plt.close()

# 5. One-Time vs Repeat Customers
customer_orders_plot = (
    sales.dropna(subset=["customerid"])
    .groupby("customerid")["invoiceno"]
    .nunique()
)

one_time = (customer_orders_plot == 1).sum()
repeat = (customer_orders_plot > 1).sum()

plt.figure(figsize=(8, 8))

plt.pie(
    [one_time, repeat],
    labels=["One-Time Customers", "Repeat Customers"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"edgecolor": "white"}
)

plt.title("Customer Segmentation", fontsize=16, weight="bold")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "05_customer_segmentation.png", dpi=300)
plt.show()
plt.close()

print("\nAll five visualizations saved successfully!")
print("Image folder:", IMAGE_DIR)


# ==========================================
# CANCELLATION ANALYSIS VISUALIZATIONS
# ==========================================

# Filter cancellation transactions
cancellations = df[
    df["transaction_type"] == "Cancellation"
].copy()

# 6. Monthly Cancellation Trend
monthly_cancellations = (
    cancellations.assign(
        month=cancellations["invoicedate"].dt.to_period("M").dt.to_timestamp()
    )
    .groupby("month")
    .size()
    .sort_index()
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=monthly_cancellations.index,
    y=monthly_cancellations.values,
    marker="o"
)

plt.title("Monthly Cancellation Trend", fontsize=16, weight="bold")
plt.xlabel("Month")
plt.ylabel("Number of Cancellation Records")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "06_monthly_cancellation_trend.png", dpi=300)
plt.show()
plt.close()


# 7. Monthly Cancellation Value Trend
monthly_cancellation_value = (
    cancellations.assign(
        month=cancellations["invoicedate"].dt.to_period("M").dt.to_timestamp(),
        cancellation_amount=cancellations["sales_amount"].abs()
    )
    .groupby("month")["cancellation_amount"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=monthly_cancellation_value.index,
    y=monthly_cancellation_value.values,
    marker="o"
)

plt.title("Monthly Cancellation Value Trend", fontsize=16, weight="bold")
plt.xlabel("Month")
plt.ylabel("Cancellation Value (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "07_monthly_cancellation_value.png", dpi=300)
plt.show()
plt.close()

print("\nCancellation visualizations saved successfully!")
