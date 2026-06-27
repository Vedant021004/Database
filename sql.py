import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password='',
    database="world"
)


import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="world"
)

cursor = conn.cursor()

query = """
INSERT INTO city
(ID, Name, CountryCode, District, Population)
VALUES (%s, %s, %s, %s, %s)
"""

values = (50100, "Vedant Cityr", "INDIA", "Maharashtraa", 10000000)

cursor.execute(query, values)

conn.commit()

print("Data Inserted Successfully!")

cursor.close()
conn.close()



print(conn)

print(pd.read_sql_query("SELECT * FROM city ", conn))
print(pd.read_sql_query("SELECT * FROM city WHERE Name Like 'Kabul'", conn))