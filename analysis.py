import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data = pd.read_csv("SuperStoreOrders.csv")
print(data.head())
print(data.shape)
print(data.columns)
print(data.info())
#rows and columns = 51290,21


#check missing values
print(data.isnull().sum())
#check duplicates
print("number of duplicates:", data.duplicated().sum())

""" missing values = 0 
duplicate values = 0     """

#convert data columns to datetime format
data["order_date"] = pd.to_datetime(data["order_date"], format = "mixed")
data["ship_date"] = pd.to_datetime(data["ship_date"], format = "mixed")

#actual analysis
print(data.dtypes)
#changing datatype of sales from string to float
data["sales"] = data["sales"].str.replace(r"[\s,]", "",regex = True).astype(float)
print("total sales: ", data["sales"].sum())
print("total profit: ", data["profit"].sum())
print("profit margin: ", (data["profit"].sum() / data["sales"].sum())*100)

""" total sales = 1,26,42,905 
total profit = 14,69,034
profit margin = 11.6194404
"""
sales_acc_category = data.groupby("category")["sales"].sum()
print(sales_acc_category.sort_values(ascending = False))
profit_acc_category = data.groupby("category")["profit"].sum()
print(profit_acc_category.sort_values(ascending = False))
print(data.groupby("category")[["profit","sales"]].sum())
salesbyproduct = data.groupby("product_name")["sales"].sum()
print(salesbyproduct.sort_values(ascending = False).head(10))
salesbyregion = data.groupby("region")["sales"].sum()
print(salesbyregion.sort_values(ascending = False))
salesbyyear = data.groupby("year")["sales"].sum()
print(salesbyyear)
profit_acc_product = data.groupby("product_name")["profit"].sum()
print(profit_acc_product.sort_values(ascending = False).head(10))
#display firt 5 product with minimum profit(loss)
print(profit_acc_product.sort_values())
salesbysegment = data.groupby("segment")["sales"].sum()
print(salesbysegment.sort_values(ascending = False))
sales_by_ship = data.groupby("ship_mode")["sales"].sum()
print(sales_by_ship.sort_values(ascending = False))
profitbysegment = data.groupby("segment")["profit"].sum()
print(profitbysegment.sort_values(ascending = False))
discount_profit = data.groupby("discount")["profit"].mean()
print("average profit by discount:")
print(discount_profit)
monthlysales = data.groupby(data["order_date"].dt.month)["sales"].sum()
print(monthlysales.sort_values(ascending = False))
category_margin = (profit_acc_category / sales_acc_category) * 100
print("profit margin as per category: ")
print(category_margin)
data["shipping_days"] = (data["ship_date"]-data["order_date"]).dt.days
print("average shipping days: ")
print(data["shipping_days"].mean())
shippingbymode = data.groupby("ship_mode")["shipping_days"].mean().sort_values()
print(shippingbymode)

"""" max sales acc to category = technology(47,44,691)
max profit acc to category = technology(6,63,778.73318)
category with max margin = technology(13.9899), office supplies(13.6896)
product with max sale = apple smart phone, full size(86,936.0)
product with maximum profit = canon imageCLASS 2200 Advanced Copier (25,199.9280)
product with least profit(max loss) = cubify cubex 3d printer double head print (-8879.9704)
segment with maximum sales = consumer(65,08,141)
segment with maximum profit = consumer(7,49,239.78206)
ship mode with max sale = standard class(75,78,889)
region with maximum sales = central(28,22,399.0)
month with max sales = ddecember(13,83,376) 
average shipping days = 5.07
avg shipping days for std class = 6.21
avg shipping days for same day = 0.06"""

#plots
#bar chart(sales according to category)
sales_acc_category.plot(kind = "bar")
plt.title("total sales by category")
plt.xlabel("Category")
plt.ylabel("total sales")
plt.ticklabel_format(style="plain", axis = "y")
plt.savefig("sales_acc_category.png")
plt.figure()
plt.show()

#line chart(sales per year)
salesbyyear.plot(kind = "line", marker = "o")
plt.title("Sales trend by year")
plt.xlabel("year")
plt.ylabel("total sales")
plt.ticklabel_format(style = "plain", axis = "y")
plt.figure()
plt.savefig("sales_by_year.png")
plt.show()

#bar chart(profit according to segment)
plt.figure()
profitbysegment.plot(kind = "bar")
plt.title("profit by customer segment")
plt.xlabel("customer segment")
plt.ylabel("total profit")
plt.ticklabel_format(style = "plain", axis ="y")
plt.savefig("profit_by_segment.png")
plt.show()

#line chart(monthly sales)
plt.figure()
monthlysales.plot(kind ="line", marker = "o")
plt.title("mothly sales trend")
plt.xlabel("month")
plt.ylabel("total sales")
plt.ticklabel_format(style = "plain", axis = "y")
plt.savefig("monthly_sales.png")
plt.show()

#bar chart(profit margin by category)
plt.figure()
category_margin.plot(kind = "bar")
plt.title("profit margin by category")
plt.xlabel("category")
plt.ylabel("profit margin (%)")
plt.savefig("profit_margin_bycategory.png")
plt.show()

#bar chart(avg shipping days by ship mode)
plt.figure()
shippingbymode.plot(kind = "bar")
plt.title("average shipping days by ship mode")
plt.xlabel("ship mode")
plt.ylabel("average shipping days")
plt.savefig("shippingdays_bymode.png")
plt.show()








