from src.config.dbconfig import conn
import pandas as pd

cursor = conn.cursor()

cursor.execute("SELECT * FROM fintech_savings_dormancy")

df = pd.DataFrame(cursor.fetchall())

df.to_csv("data/exported/fintech_savings_dormancy.csv", index=False)