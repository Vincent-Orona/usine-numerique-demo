import pandas as pd

df = pd.read_csv("data/production.csv", parse_dates=["horodatage"])

print("Colonnes :", list(df.columns))
print()
print("Pièces par poste :")
print(df.groupby("poste")[["pieces_produites", "pieces_rebut"]].sum())
print()
taux = df.groupby("poste")["pieces_rebut"].sum() / df.groupby("poste")["pieces_produites"].sum()
print("Taux de rebut par poste :")
print((taux * 100).round(2))
print()
print("Minutes d'arrêt par cause :")
print(df[df["etat"] == "ARRET"].groupby("cause_arret").size())