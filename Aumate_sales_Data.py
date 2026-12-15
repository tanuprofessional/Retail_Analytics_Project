# import pandas as pd
# import random
# customers=[
#     "Rahul Sharma","Priya Singh","Aman YAdav","Neha Kapoor", "Mohit Verma","Anjali Gupta"]
# cities=["Delhi","Mumbai","Lucknow","Jaipur","Chandigarh"]
# products={"Kurti":("Women Wear",799,500),"Gown":("Women Wear",2499,1800),"Saree":("Traditional",1999,1400),"Jeans":("Men Wear",1499,1000),"Shirt":("Men Wear",899,550),"T-Shirt":("Men Wear",599,350)}
# Data=[]
# for order_id in range(1001,1051):
#     product= random.choice(list(products.keys()))
#     category,unit_price,cost_price=products[product]
#     Data.append([order_id,random.choice(customers),random.choice(cities),product,category,random.randint(1,5),unit_price,cost_price])
#     df=pd.DataFrame(Data,columns=["Order_ID","Customer_Name","City","Product","Category","Quantity","Unit_Price","Cost_Price"])
# print(df.head(50))
# df.to_excel("Sales.xlsx",index=False)
# print( "successfully ho gya hai " )
# df=pd.read_excel('Sales.xlsx')
# df['Revenue']=df['Quantity']*df['Unit_Price']
# df.to_excel("Sales.xlsx",index=False)
# print(df.head(50))
# df=pd.read_excel('Sales.xlsx')
# df['Profit']=(df['Unit_Price']-df["Cost_Price"])*df["Quantity"]
# df.to_excel("Sales.xlsx",index=False)
# print("Successfully") 
# x=df.groupby("Customer_Name")["Cost_Price"].sum()
# print(x)
# print(df.shape)
# print(df.size)
# print(df.info)
# print(df.describe)
# V=df["Revenue"].sum()
# print(V)
# df.to_excel("Sales.xlsx",index=False)
# print("successfully")
# F=df.groupby("Revenue")["City"].sum()
# print(F)
# G=df.groupby("Product")["Revenue"].sum()
# print(G)
# import numpy as np
# L=np.max("Revenue")
# print(L)
# print("Mean   :", np.mean(df['Revenue']))
# print("Median :", np.median(df['Revenue']))
# print("Max    :", np.max(df['Revenue']))
# print("Min    :", np.min(df['Revenue']))
# print("Std    :", np.std(df['Revenue']))

# th=df.groupby("City")["Revenue"].sum()
# print(th)

# z=df.groupby("Category")["Revenue"].sum()
# print(z)
import mysql.connector
print("successful")
