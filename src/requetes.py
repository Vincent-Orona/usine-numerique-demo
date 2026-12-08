import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://usine:usine_dev@localhost:5432/usine")

requete = """
SELECT poste,
       COUNT(*) AS minutes_totales,
       SUM(CASE WHEN etat = 'PRODUCTION' THEN 1 ELSE 0 END) AS minutes_prod,
       SUM(pieces_produites) AS produites,
       SUM(pieces_bonnes) AS bonnes,
       ROUND(100.0 * SUM(CASE WHEN etat = 'PRODUCTION' THEN 1 ELSE 0 END) / COUNT(*), 1) AS dispo_pct,
       ROUND(100.0 * SUM(pieces_bonnes) / SUM(pieces_produites), 1) AS qualite_pct
FROM production
GROUP BY poste
ORDER BY poste;
"""

print(pd.read_sql(requete, engine))