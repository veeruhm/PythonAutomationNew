import pandas as pd
#pd.read_sql("query","connection_info")

from sqlalchemy import create_engine

mysql_engine = create_engine("mysql+pymysql://root:system@localhost:3306/sql_1")

df=pd.read_sql("select * from customers", mysql_engine)
print(df)
'''

import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system",
    database="sql_1"
)

query = "SELECT * FROM customers"

df = pd.read_sql(query, conn)
print(df.head())'''
