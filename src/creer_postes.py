import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://usine:usine_dev@localhost:5432/usine")

postes = pd.DataFrame({
    "poste": ["P1_Alimentation", "P2_Assemblage", "P3_Vision", "P4_Etancheite", "P5_Emballage"],
    "cadence_nominale": [30, 30, 30, 28, 30],
})
postes.to_sql("postes", engine, if_exists="replace", index=False)
print("Table postes créée :", len(postes), "lignes")