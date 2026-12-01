import pytest

from gestion_notes.lecture import lire_csv


def test_lecture(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("# nom;notes\nAbena;12;14,5\nBella;10\n", encoding="utf-8")
    assert lire_csv(fichier) == {"Abena": [12.0, 14.5], "Bella": [10.0]}


def test_note_invalide(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;abc\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Ligne 1"):
        lire_csv(fichier)


def test_note_hors_bornes(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;25\n", encoding="utf-8")
    with pytest.raises(ValueError, match="entre 0 et 20"):
        lire_csv(fichier)


def test_nom_en_double(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12\nBella;10\nAbena;15\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Abena"):
        lire_csv(fichier)
