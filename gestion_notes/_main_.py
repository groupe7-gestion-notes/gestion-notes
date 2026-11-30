"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER", help="exporter le classement en CSV")
    parser.add_argument("--json", metavar="FICHIER", help="exporter le classement en JSON")
    parser.add_argument(
        "--tri", choices=["moyenne", "nom"], default="moyenne", help="ordre d'affichage"
    )
    args = parser.parse_args(argv)

    etudiants = {}
    for nom, notes in lire_csv(args.fichier).items():
        if not notes:
            print(f"Avertissement : {nom} n'a aucune note, ignoré", file=sys.stderr)
        else:
            etudiants[nom] = notes

    lignes = classer(etudiants)
    ordre = sorted(lignes, key=lambda ligne: ligne[1]) if args.tri == "nom" else lignes
    for rang, nom, moy in ordre:
        verdict = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy):<11} {verdict}")
    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")


if _name_ == "_main_":
    main()
