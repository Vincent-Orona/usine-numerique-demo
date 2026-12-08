import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/production.csv")
engine = create_engine("postgresql+psycopg2://usine:usine_dev@localhost:5432/usine")
df.to_sql("production", engine, if_exists="replace", index=False)
print("Table production chargée dans PostgreSQL :", len(df), "lignes")