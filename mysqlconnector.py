# import mysql.connector as sql
# print("successfully")
# import mysql.connector


# connection = mysql.connector.connect( host="localhost",
# user="root",
# password="root123", 
# database="retail_analytics")
# cursor=connection.cursor()
# cursor.execute("SHOW TABLES")
# for table in cursor.fetchall():
#  print(table[0])
# # cursor.close()
# print("Connected Successfully!")
# # connection.close()
# import pandas as pd
# df=pd.read_excel('Sales.xlsx')
# # print(df.head(5))
# df=pd.read_csv("Sales.csv")
# print(df.tail(5))




# # insert querryies

# query =""" INSERT INTO sales
# (Order_ID,Customer_Name,City,Product,Category,Quantity,Unit_Price,Cost_Price,Revenue)
# values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
# first_row = df.iloc[0]
# query,
# ( int(first_row["Order_ID"]),first_row["Customer_Name"],first_row["City"],first_row["Product"],first_row["Category"],int(first_row["Quantity"]),int(first_row["Unit_Price"]),int(first_row["Cost_Price"]),int(first_row["Revenue"]))

# values =(
# int(first_row["Order_ID"]),first_row["Customer_Name"],first_row["City"],first_row["Product"],first_row["Category"],int(first_row["Quantity"]),int(first_row["Unit_Price"]),int(first_row["Cost_Price"]),int(first_row["Revenue"]))

# cursor.execute(query, values)
# connection.commit()




import pandas as pd
import mysql.connector

# ==========================
# Read Excel File
# ==========================
df = pd.read_csv(r"C:\Users\Sonu Computer\Desktop\Retail_Analytics_Project\Sales.csv")

print(f"Total Rows in Excel : {len(df)}")

# ==========================
# MySQL Connection
# ==========================
connection = mysql.connector.connect(
host="localhost",
user="root",
password="root123",
database="Retail_Analytics"
)

print("✅ Connection Successful")

cursor = connection.cursor()

# ==========================
# SQL Query
# ==========================
query = """
INSERT INTO Sales
(Order_ID, Customer_Name, City, Product, Category,
Quantity, Unit_Price, Cost_Price, Revenue)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# ==========================
# Insert All Rows
# ==========================
for index, row in df.iterrows():

 values = (
int(row["Order_ID"]),
row["Customer_Name"],
row["City"],
row["Product"],
row["Category"],
int(row["Quantity"]),
int(row["Unit_Price"]),
int(row["Cost_Price"]),
int(row["Revenue"]))

cursor.execute(query, values)

# ==========================
# Save Changes
# ==========================
connection.commit()

print(f"✅ {cursor.rowcount} row(s) inserted successfully.")

# ==========================
# Close Connection
# ==========================
cursor.close()
connection.close()

print("✅ Connection Closed")