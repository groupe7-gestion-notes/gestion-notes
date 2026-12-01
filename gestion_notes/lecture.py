"""Lecture d'un fichier de notes au format CSV.

Format attendu : une ligne par étudiant, séparateur point-virgule,
le nom puis les notes sur 20. Exemple : « Abena;12;14;15 ».
"""
import csv


def _convertir(texte, numero, nom):
    """Convertit un texte en note entre 0 et 20, sinon explique l'erreur."""
    try:
        valeur = float(texte.replace(",", "."))
    except ValueError:
        raise ValueError(
            f"Ligne {numero} ({nom}) : « {texte} » n'est pas une note"
        ) from None
    if not 0 <= valeur <= 20:
        raise ValueError(
            f"Ligne {numero} ({nom}) : la note {valeur} doit être entre 0 et 20"
        )
    return valeur


def lire_csv(chemin):
    """Renvoie un dictionnaire {nom: [notes]}."""
    etudiants = {}
    with open(chemin, encoding="utf-8", newline="") as f:
        for numero, ligne in enumerate(csv.reader(f, delimiter=";"), start=1):
            if not ligne or ligne[0].startswith("#"):
                continue
            nom, *notes = ligne
            nom = nom.strip()
            if nom in etudiants:
                raise ValueError(f"Ligne {numero} : nom en double dans le CSV : {nom}")
            etudiants[nom] = [_convertir(n, numero, nom) for n in notes if n.strip()]
    return etudiants
