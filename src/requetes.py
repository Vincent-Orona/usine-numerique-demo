import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://usine:usine_dev@localhost:5432/usine")

requete = """
SELECT pr.poste,
       ROUND(100.0 * SUM(CASE WHEN pr.etat = 'PRODUCTION' THEN 1 ELSE 0 END) / COUNT(*), 1) AS dispo_pct,
       ROUND(100.0 * SUM(pr.pieces_produites)
             / (po.cadence_nominale * SUM(CASE WHEN pr.etat = 'PRODUCTION' THEN 1 ELSE 0 END)), 1) AS perf_pct,
       ROUND(100.0 * SUM(pr.pieces_bonnes) / SUM(pr.pieces_produites), 1) AS qualite_pct,
       ROUND(100.0 * SUM(pr.pieces_bonnes) / (po.cadence_nominale * COUNT(*)), 1) AS trs_pct
FROM production pr
JOIN postes po ON po.poste = pr.poste
GROUP BY pr.poste, po.cadence_nominale
ORDER BY trs_pct;
"""

print(pd.read_sql(requete, engine))