import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/sales.csv")
print(df)
print(df.head())
print(df.tail())
print(df.shape)
df.info()
print(df.describe())
df["date"] = pd.to_datetime(df["date"])
print(df.isnull().sum())
df = df.drop_duplicates()
print("Duplicate records:", df.duplicated().sum())
print(df[["customer", "product"]])
print("Average price:", df["price"].mean())
print("Highest price:", df["price"].max())
result = df[df["quantity"] > 1]
print(result)
print("Total orders:", len(df))
df["revenue"] = df["quantity"] * df["price"]
print(df[["product", "quantity", "price", "revenue"]])
total_revenue = df["revenue"].sum()
print("Total Revenue:", total_revenue)
product_revenue = df.groupby("product")["revenue"].sum()

print(product_revenue)
category_revenue = df.groupby("category")["revenue"].sum()

print(category_revenue)
top_products = df.groupby("product")["quantity"].sum()

print(top_products.sort_values(ascending=False))
product_revenue = df.groupby("product")["revenue"].sum()

highest_revenue = product_revenue.idxmax()

print("Highest revenue product:", highest_revenue)
print("Revenue:", product_revenue.max())
month_date_column = df["date"].dt.month
print("month date column:", month_date_column)
monthly_revenue = df.groupby(month_date_column)["revenue"].sum()
monthly_highest_revenue = monthly_revenue.idxmax()

print("Highest revenue month:", monthly_highest_revenue)
print("Highest monthly revenue:", monthly_revenue.max())
import matplotlib.pyplot as plt

monthly_revenue.plot(kind="bar")

plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=0)

plt.show()

month_names = {1: "January", 2: "February", 3: "March"}

plt.figure(figsize=(8, 5))

plt.bar(monthly_revenue.index, monthly_revenue.values, color="green", width=0.5)

plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid(axis="y")

for i, value in enumerate(monthly_revenue.values):
    plt.text(i, value, str(value), ha="center")

plt.show()
product_revenue = df.groupby("product")["revenue"].sum()

plt.figure(figsize=(9, 5))

plt.bar(product_revenue.index, product_revenue.values, color="green", width=0.5)

plt.title("Product-wise Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.grid(axis="y")

for i, value in enumerate(product_revenue.values):
    plt.text(i, value, str(value), ha="center")

plt.show()
customer_revenue = df.groupby("customer")["revenue"].sum()

print("Customer-wise Revenue:")
print(customer_revenue)
highest_customer = customer_revenue.idxmax()

print("Highest Spending Customer:", highest_customer)
print("Total Spending:", customer_revenue.max())
customer_orders = df.groupby("customer")["order_id"].count()

print("Customer Orders:", customer_orders)

customer_revenue = df.groupby("customer")["revenue"].sum()

plt.figure(figsize=(8, 5))

plt.bar(customer_revenue.index, customer_revenue.values, color="orange", width=0.5)

plt.title("Customer-wise Revenue")
plt.xlabel("Customers")
plt.ylabel("Revenue")

plt.grid(axis="y")

for i, value in enumerate(customer_revenue.values):
    plt.text(i, value, str(value), ha="center")

plt.show()

best_selling = df.groupby("product")["quantity"].sum()

print(best_selling)

print("Best-selling product:", best_selling.idxmax())
print("Units sold:", best_selling.max())
lowest_selling = df.groupby("product")["quantity"].sum()

print("Lowest-selling product:", lowest_selling.idxmin())
print("Units sold:", lowest_selling.min())
product_revenue = df.groupby("product")["revenue"].sum()

print("Product Revenue:")
print(product_revenue)
product_quantity = df.groupby("product")["quantity"].sum()

print("Product Quantity:")
print(product_quantity)
high_revenue = product_revenue[product_revenue > 50000]

print("High Revenue Products:")
print(high_revenue)
revenue_below_10000 = product_revenue[product_revenue < 10000]
print("below 10000 revenue:")
print(revenue_below_10000)
quantity_greater_than_3 = product_quantity[product_quantity > 3]
print("quantity greater than 3:")
print(quantity_greater_than_3)
high_revenue = product_revenue[product_revenue > 50000]

print("High Revenue Products:")
print(high_revenue)
highest_product = product_revenue.idxmax()

print("Highest Revenue Product:", highest_product)
customer_purchased_unit = df.groupby("customer")["quantity"].sum()
print("customer purchased unit:")
print(customer_purchased_unit)
highest_quantity_customer = customer_purchased_unit.idxmax()

print("Customer:", highest_quantity_customer)
print("Total units:", customer_purchased_unit.max())
lowest_quntity_customer = customer_purchased_unit.idxmin()
print("customer:", lowest_quntity_customer)
print("total units:", customer_purchased_unit.min())
customer_orders = df.groupby("customer")["order_id"].count()

print("Customer Order Count:")
print(customer_orders)
most_orders = customer_orders.idxmax()

print("Customer with most orders:", most_orders)
print("Total orders:", customer_orders.max())
fewest_orders = customer_orders.idxmin()
print("customer with fewest order:", fewest_orders)
print("average orders:", customer_orders.mean())
monthly_revenue = df.groupby(df["date"].dt.month)["revenue"].sum()
print("monthly revenue:", monthly_revenue)
monthly_growth = monthly_revenue.pct_change() * 100

print("Monthly Sales Growth:")
print(monthly_growth)
highest_revenue_month = monthly_revenue.idxmax()
print("highest revenue month:", highest_revenue_month)
total_revenue = df["revenue"].sum()

product_revenue = df.groupby("product")["revenue"].sum()

revenue_percentage = (product_revenue / total_revenue) * 100

print("Revenue Contribution:")
print(revenue_percentage)
lowest_contribution = revenue_percentage.idxmin()

print("Lowest contribution product:", lowest_contribution)
print("Contribution:", revenue_percentage.min())
category_revenue = df.groupby("category")["revenue"].sum()

print("Category Revenue:")
print(category_revenue)
category_percentage = (category_revenue / total_revenue) * 100

print("Category Contribution:")
print(category_percentage)
highest_category_revenue = category_revenue.idxmax()
print("highest category revenue:", highest_category_revenue)
lowest_catagory_revenue = category_revenue.idxmin()
print("lowest catagouy revenue:", lowest_catagory_revenue)
Highest_category_revenue = category_revenue.max()
print("Highest category revenue:", Highest_category_revenue)
total_revenue = df["revenue"].sum()
total_orders = df["order_id"].count()
average_revenue = df["revenue"].mean()

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Average Revenue:", average_revenue)
df["revenue"] = df["quantity"] * df["price"]

print(df[["product", "quantity", "price", "revenue"]])
print("Total Revenue:", df["revenue"].sum())
total_revenue = df["revenue"].sum()
total_orders = df["order_id"].count()
average_revenue = df["revenue"].mean()

best_selling_product = df.groupby("product")["quantity"].sum().idxmax()

highest_revenue_product = df.groupby("product")["revenue"].sum().idxmax()

highest_customer = df.groupby("customer")["revenue"].sum().idxmax()

summary = {
    "Total Revenue": total_revenue,
    "Total Orders": total_orders,
    "Average Order Revenue": average_revenue,
    "Best Selling Product": best_selling_product,
    "Highest Revenue Product": highest_revenue_product,
    "Highest Spending Customer": highest_customer,
}

print("\n----- BUSINESS SUMMARY REPORT -----")

for key, value in summary.items():
    print(key, ":", value)
    import pandas as pd

product_report = df.groupby("product").agg({"quantity": "sum", "revenue": "sum"})

print(product_report)
product_report.to_csv("output/product_report.csv")

print("Product report exported successfully!")
product_report.to_excel("output/product_report.xlsx")

print("Excel report exported successfully!")
product_report = df.groupby("product").agg({"quantity": "sum", "revenue": "sum"})

customer_report = df.groupby("customer")["revenue"].sum()

category_report = df.groupby("category")["revenue"].sum()
with pd.ExcelWriter("output/business_report.xlsx") as writer:

    product_report.to_excel(writer, sheet_name="Products")

    customer_report.to_excel(writer, sheet_name="Customers")

    category_report.to_excel(writer, sheet_name="Categories")

print("Business report exported successfully!")
import matplotlib.pyplot as plt

product_revenue = df.groupby("product")["revenue"].sum()

plt.figure(figsize=(8, 5))

plt.bar(product_revenue.index, product_revenue.values)

plt.title("Product-wise Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.grid(axis="y")

plt.show()
plt.savefig("output/product_revenue.png")

plt.show()

print("Chart saved successfully!")
monthly_revenue = df.groupby(df["date"].dt.month)["revenue"].sum()

plt.figure(figsize=(8, 5))

plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.savefig("output/monthly_revenue.png")

plt.show()
total_revenue = df["revenue"].sum()

total_orders = df["order_id"].count()

average_revenue = df["revenue"].mean()

best_selling_product = df.groupby("product")["quantity"].sum().idxmax()

highest_revenue_product = df.groupby("product")["revenue"].sum().idxmax()

highest_customer = df.groupby("customer")["revenue"].sum().idxmax()

highest_category = df.groupby("category")["revenue"].sum().idxmax()
report = f"""
=====================================
       E-COMMERCE BUSINESS REPORT
=====================================

Total Revenue          : Rs.{total_revenue}
Total Orders           : {total_orders}
Average Order Revenue  : Rs.{average_revenue}

Best Selling Product   : {best_selling_product}
Highest Revenue Product: {highest_revenue_product}
Top Customer           : {highest_customer}
Top Category           : {highest_category}

=====================================
             END OF REPORT
=====================================
"""

print(report)
with open("output/business_summary.txt", "w") as file:
    file.write(report)

print("Business summary saved successfully!")
