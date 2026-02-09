import pandas as pd
import oracledb
#pd.read_sql("query","connection_info")

from sqlalchemy import create_engine
'''
oracle_engine = create_engine("oracle+cx_oracle://system:Sys2026@localhost:1521/orcl")
mysql_engine = create_engine("mysql+pymysql://root:system@localhost:3306/sql_1")
df = pd.read_sql("select * from customers", oracle_engine)
print(df)
df.to_sql("cust_info", mysql_engine, index=False)
'''
oracle_conn = oracledb.connect(
    user = 'System',
    password = 'Sys2026',
    dsn ='localhost:1521/orcl'
)
df = pd.read_sql("select * from customers" ,con = oracle_conn)
print(df)
oracle_conn.close()