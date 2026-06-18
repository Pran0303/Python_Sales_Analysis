import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

df["Revenue"] = df["Quantity"] * df["Price"]
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%B")

print("===== Python Sales Analysis Dashboard =====\n")

total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()
best_product = df.groupby("Product")["Revenue"].sum().idxmax()
best_category = df.groupby("Category")["Revenue"].sum().idxmax()

print(f"Total Revenue: R{total_revenue:,.2f}")
print(f"Total Units Sold: {total_quantity}")
print(f"Best Product: {best_product}")
print(f"Best Category: {best_category}")

print("\nRevenue By Product:")
print(df.groupby("Product")["Revenue"].sum())

print("\nRevenue By Category:")
print(df.groupby("Category")["Revenue"].sum())

category_sales = df.groupby("Category")["Revenue"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue (R)")
plt.tight_layout()
plt.savefig("revenue_by_category.png")
plt.show()

product_sales = df.groupby("Product")["Revenue"].sum()

plt.figure()
product_sales.plot(kind="bar")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (R)")
plt.tight_layout()
plt.savefig("revenue_by_product.png")
plt.show()

monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure()
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (R)")
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.show()