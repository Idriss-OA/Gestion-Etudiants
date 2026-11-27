
class Etudiant:
    def __init__(self, nom, prenom, age):
        self.nom = nom
        self.prenom = prenom
        self.age = age

    def afficher(self):
        print(f"Nom : {self.nom}")
        print(f"Prenom : {self.prenom}")
        print(f"Age : {self.age}")
