import numpy as np
import csv
months = []
products = []
units = []
prices = []

with open("sales_data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        months.append(row["Month"])
        products.append(row["Product"])
        units.append(int(row["Units_Sold"]))
        prices.append(float(row["Price"]))

print("Data Loaded Successfully!")
units = np.array(units)
prices = np.array(prices)
revenue = units * prices
print("Revenue per record:", revenue)
total_sales = np.sum(revenue)
print("\nTotal Sales Revenue:", total_sales)
unique_months = list(set(months))

print("\nMonthly Revenue:")
for month in unique_months:
    month_revenue = np.sum(
        [revenue[i] for i in range(len(months)) if months[i] == month]
    )
    print(month, ":", month_revenue)
average_sales = np.mean(revenue)
print("\nAverage Sales Revenue:", average_sales)
max_index = np.argmax(units)
print("\nTop Selling Product:", products[max_index])
