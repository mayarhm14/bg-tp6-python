#initialisation de la liste des etudiants(slide 26)
students = [
    {"mat": 1000, "nom": "JOHN", "prenom": "DOE", "note": 14.5},
    {"mat": 2000, "nom": "BOB", "prenom": "CARLTON", "note": 7.1},
    {"mat": 3000, "nom": "RAYANE", "prenom": "SMITH", "note": 13.3}
]

# Déclaration des fonctions (slide 40)
def A(students: list) -> list:
    resultats = []
#Boucle pour parcourir la liste des étudiants et déterminer leur statut (slide 38)
    for student in students:
        resultat = {
            "mat": student["mat"],
            "result": "ADMIS" if B(student["note"]) else "AJOURNEE"
        }
        resultats.append(resultat)

    return resultats 

def B(note:float)->bool:
     return note>=10

def C(students: list) -> None:
    for student in students:
#condition pour déterminer le statut de l'etudiant par rapport à sa note (slide 35)
        statut = "ADMIS" if B(student["note"]) else "AJOURNEE"
        print(f'{student["mat"]}: {statut}')


#TEST
print(A(students))
print(B(7.1))
C(students)