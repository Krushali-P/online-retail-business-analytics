
import pandas as pd
from pathlib import Path

# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "data" / "cleaned" / "online_retail_cleaned.csv"

REPORT_DIR = PROJECT_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_PATH = REPORT_DIR / "business_analysis_report.txt"

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(DATA_PATH)
df["invoicedate"] = pd.to_datetime(df["invoicedate"])

sales = df[df["transaction_type"] == "Sale"].copy()
cancellations = df[df["transaction_type"] == "Cancellation"].copy()

customer_sales = sales.dropna(subset=["customerid"])

# ==========================================
# BUSINESS KPIs
# ==========================================

total_revenue = sales["sales_amount"].sum()
total_orders = sales["invoiceno"].nunique()
total_customers = customer_sales["customerid"].nunique()

cancellation_value = cancellations["sales_amount"].abs().sum()
total_cancellation_records = len(cancellations)

average_order_value = total_revenue / total_orders

# ==========================================
# MONTHLY REVENUE
# ==========================================

monthly_revenue = (
    sales.groupby(sales["invoicedate"].dt.to_period("M"))["sales_amount"]
    .sum()
    .sort_values(ascending=False)
)

# ==========================================
# PRODUCT ANALYSIS
# ==========================================

top_products = (
    sales.groupby("stockcode")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# ==========================================
# COUNTRY ANALYSIS
# ==========================================

top_countries = (
    sales.groupby("country")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# ==========================================
# CUSTOMER ANALYSIS
# ==========================================

top_customers = (
    customer_sales.groupby("customerid")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

customer_orders = (
    customer_sales.groupby("customerid")["invoiceno"]
    .nunique()
)

one_time_customers = (customer_orders == 1).sum()
repeat_customers = (customer_orders > 1).sum()

# ==========================================
# CANCELLATION ANALYSIS
# ==========================================

monthly_cancellation_value = (
    cancellations.groupby(
        cancellations["invoicedate"].dt.to_period("M")
    )["sales_amount"]
    .apply(lambda x: x.abs().sum())
    .sort_values(ascending=False)
)

# ==========================================
# GENERATE REPORT
# ==========================================

with open(REPORT_PATH, "w", encoding="utf-8") as report:

    report.write("=" * 65 + "\n")
    report.write("ONLINE RETAIL - BUSINESS ANALYSIS REPORT\n")
    report.write("=" * 65 + "\n\n")

    report.write("1. OVERALL BUSINESS PERFORMANCE\n")
    report.write("-" * 45 + "\n")
    report.write(f"Total Revenue: £{total_revenue:,.2f}\n")
    report.write(f"Total Orders: {total_orders:,}\n")
    report.write(f"Total Customers: {total_customers:,}\n")
    report.write(f"Average Order Value: £{average_order_value:,.2f}\n")
    report.write(f"Cancellation Value: £{cancellation_value:,.2f}\n")
    report.write(
        f"Cancellation Records: {total_cancellation_records:,}\n\n"
    )

    report.write("2. MONTHLY REVENUE PERFORMANCE\n")
    report.write("-" * 45 + "\n")

    for month, revenue in monthly_revenue.items():
        report.write(f"{month}: £{revenue:,.2f}\n")

    report.write("\n3. TOP 10 PRODUCTS BY REVENUE\n")
    report.write("-" * 45 + "\n")

    for product, revenue in top_products.items():
        report.write(f"Product {product}: £{revenue:,.2f}\n")

    report.write("\n4. TOP 10 COUNTRIES BY REVENUE\n")
    report.write("-" * 45 + "\n")

    for country, revenue in top_countries.items():
        report.write(f"{country}: £{revenue:,.2f}\n")

    report.write("\n5. TOP 10 CUSTOMERS BY REVENUE\n")
    report.write("-" * 45 + "\n")

    for customer, revenue in top_customers.items():
        report.write(f"Customer {customer}: £{revenue:,.2f}\n")

    report.write("\n6. CUSTOMER SEGMENTATION\n")
    report.write("-" * 45 + "\n")
    report.write(f"One-Time Customers: {one_time_customers:,}\n")
    report.write(f"Repeat Customers: {repeat_customers:,}\n")

    report.write("\n7. MONTHLY CANCELLATION VALUE\n")
    report.write("-" * 45 + "\n")

    for month, value in monthly_cancellation_value.items():
        report.write(f"{month}: £{value:,.2f}\n")

    report.write("\n" + "=" * 65 + "\n")
    report.write("END OF REPORT\n")
    report.write("=" * 65 + "\n")

print("Business analysis report generated successfully!")
print("Report saved at:", REPORT_PATH)

