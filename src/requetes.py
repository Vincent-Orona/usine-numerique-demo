import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://usine:usine_dev@localhost:5432/usine")

requete = """
SELECT poste,
       SUM(pieces_produites) AS produites,
       SUM(pieces_rebut)     AS rebuts,
       ROUND(100.0 * SUM(pieces_rebut) / SUM(pieces_produites), 2) AS taux_rebut_pct
FROM production
GROUP BY poste
ORDER BY taux_rebut_pct DESC;
"""

print(pd.read_sql(requete, engine))