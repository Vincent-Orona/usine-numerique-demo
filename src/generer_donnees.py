import numpy as np
import pandas as pd

np.random.seed(42)  # résultats reproductibles

POSTES = {
    "P1_Alimentation": 30,
    "P2_Assemblage": 30,
    "P3_Vision": 30,
    "P4_Etancheite": 28,
    "P5_Emballage": 30,
}
TAUX_REBUT = {
    "P1_Alimentation": 0.002,
    "P2_Assemblage": 0.008,
    "P3_Vision": 0.010,
    "P4_Etancheite": 0.025,
    "P5_Emballage": 0.003,
}
CAUSES_ARRET = ["Panne", "Changement de serie", "Attente matiere", "Reglage"]

lignes = []
debut = pd.Timestamp("2026-01-05 06:00")
nb_minutes = 8 * 60  # une journée de 8 h, 1 mesure par minute
lot = 1

for poste, cadence in POSTES.items():
    etat = "PRODUCTION"
    fin_arret = None
    for m in range(nb_minutes):
        t = debut + pd.Timedelta(minutes=m)
        # changement de lot toutes les 160 minutes
        lot = 1 + m // 160

        # gestion des arrêts aléatoires
        if etat == "ARRET" and t >= fin_arret:
            etat = "PRODUCTION"
        if etat == "PRODUCTION" and np.random.rand() < 0.01:
            etat = "ARRET"
            fin_arret = t + pd.Timedelta(minutes=int(np.random.randint(3, 20)))
            cause = np.random.choice(CAUSES_ARRET)

        if etat == "PRODUCTION":
            produites = max(0, int(np.random.normal(cadence, 1.5)))
            rebuts = np.random.binomial(produites, TAUX_REBUT[poste])
            cause_ligne = ""
        else:
            produites, rebuts = 0, 0
            cause_ligne = cause

        lignes.append({
            "horodatage": t,
            "poste": poste,
            "lot": f"LOT-2026-{lot:03d}",
            "etat": etat,
            "cause_arret": cause_ligne,
            "pieces_produites": produites,
            "pieces_rebut": rebuts,
            "pieces_bonnes": produites - rebuts,
            "temperature_c": round(np.random.normal(22, 0.5), 2),
            "pression_bar": round(np.random.normal(6.0, 0.15), 2),
        })

df = pd.DataFrame(lignes)
df.to_csv("data/production.csv", index=False)
print(df.head())
print(f"{len(df)} lignes générées")