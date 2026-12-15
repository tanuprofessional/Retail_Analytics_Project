import matplotlib.pyplot as Plt
x=["A","B","C"]
y=[10,20,25]
# Plt.bar(x,y)
# Plt.show()


# Plt.bar(x,y)
# Plt.title("Revenue Analytics")
# x_axis=Plt.xlabel("Product")
# y_axis=Plt.ylabel("Year")
# Plt.show()

# Plt.pie(y,labels=x)
# Plt.title("Revenue Analytics")
# Plt.show()


## Line charts
# Plt.plot(x,y)
# Plt.title("Revenue Analytics")
# Plt.show()


import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel('Sales.xlsx')
# G=df.groupby("Product")["Revenue"].sum()
# Plt.pie(G.values, labels=G.index)
# Plt.title("Revenue analytics by Product")
# Plt.show()

# th=df.groupby("City")["Revenue"].sum()
# print(th)
# Plt.pie(th.values, labels=th.index)
# Plt.title("Revenue analytics by City")
# Plt.show()


# z=df.groupby("Category")["Revenue"].sum()
# print(z)
# Plt.pie(z.values, labels=z.index)
# Plt.title("Revenue analytics by Category")
# Plt.show()

#  Bar chart
# th=df.groupby("City")["Revenue"].sum()
# plt.bar(th.index, th.values)
# plt.title("City-wise Revenue")
# x_axis=Plt.xlabel("City")
# y_axis=Plt.ylabel("Revenue")
# plt.show()

# #  Horizontal bar chart
# th=df.groupby("City")["Revenue"].sum()
# plt.barh(th.index, th.values)
# plt.title("City-wise Revenue")
# x_axis=Plt.xlabel("City")
# y_axis=Plt.ylabel("Revenue")
# plt.show()

# #  Bar chats of product wise 
# G=df.groupby("Product")["Revenue"].sum()
# plt.bar(G.index, G.values)
# plt.title("Product-wise Revenue")
# x_axis=Plt.xlabel("Product")
# y_axis=Plt.ylabel("Revenue")
# plt.show()
 
## Bar charts of  Category wise 
# z=df.groupby("Category")["Revenue"].sum()
# plt.bar(z.index, z.values)
# plt.title("Category-wise Revenue")
# x_axis=Plt.xlabel("Category")
# y_axis=Plt.ylabel("Revenue")
# plt.show()


# #  Line chart-city
# th=df.groupby("City")["Revenue"].sum()
# plt.plot(th.index, th.values)
# plt.title("City-wise Revenue")
# plt.show()


## Line charts = product
# G=df.groupby("Product")["Revenue"].sum()
# plt.plot(G.index, G.values)
# plt.title("Product-wise Revenue")
# plt.show()

# ##Line charts =Category
# z=df.groupby("Category")["Revenue"].sum()
# plt.plot(z.index, z.values)
# plt.title("category-wise Revenue")
# plt.show()









