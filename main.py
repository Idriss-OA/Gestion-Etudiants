
from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue")


etudiant1 = Etudiant("Ali", "Ben Salah", 21)
note1 = Note("Informatique", 16)

afficher_message()

print("\nInformations de l'etudiant :")
etudiant1.afficher()

print("\nInformations de la note :")
note1.afficher()
