import getpass 
import pandas as pd 
from sqlalchemy import create_engine
from urllib.parse import quote_plus

SERVER = "superstore-sql-server.database.windows.net"
DATABASE = "cael-superstrore-sql"
USER = input("SQL admin username: ")
PASSWORD = getpass.getpass("SQL admin password: ")



df = pd.read_csv("data/superstore_sales.csv", encoding="cp1252")
df.columns = [c.strip().replace(" ", "_").replace("-", "_") for c in df.columns]
print(f"Loaded {len(df)} rows and {len(df.columns)} columns from CSV file.")

engine = create_engine(
    f"mssql+pyodbc://{USER}:{quote_plus(PASSWORD)}@{SERVER}/{DATABASE}"
    "?driver=ODBC+Driver+18+for+SQL+Server"
)
df.to_sql("sales", engine, if_exists="replace", index=False, chunksize=500)
print("Done! Table 'sales' has been created in the database.")
