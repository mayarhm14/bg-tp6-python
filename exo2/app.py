#initialisation de la liste des comptes (slide 26)
C = [
    {"nom": "compte1", "solde": 3000.0},
    {"nom": "compte2", "solde": 750.0},
    {"nom": "compte3", "solde": 1000.0}
]

# Déclaration des fonctions (slide 40)
def deposer(c: dict, somme: float) -> dict:
#condition pour vérifier si le montant à déposer est positif (slide 35)
    if somme <= 0:
        raise ValueError("Le montant à déposer doit être positif.")

    c["solde"] += somme
    return {"compte": c["nom"], "solde": c["solde"]}


def retirer(c: dict, somme: float) -> dict:
#condition pour vérifier si le montant à retirer est positif et si le solde est suffisant (slide 35)
    if somme <= 0:
        raise ValueError("Le montant à retirer doit être positif.")
    if somme > c["solde"]:
        raise ValueError("Solde insuffisant.")

    c["solde"] -= somme
    return {"compte": c["nom"], "solde": c["solde"]}


def afficher(c: list) -> dict:

    total = sum(compte["solde"] for compte in c)
    return {"total": total}


def filtre1000(c: list) -> list:
    return [
        {"compte": compte["nom"], "solde": compte["solde"]}
#condition pour filtrer les comptes avec un solde supérieur ou égal à 1000 (slide 35)
        for compte in c
        if compte["solde"] >= 1000
    ]


def trier_par_solde(c: list) -> list:
    comptes_tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)
    return [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in comptes_tries
    ]


print(deposer(C[0], 500))
print(retirer(C[1], 100))
print(afficher(C))
print(filtre1000(C))
print(trier_par_solde(C))