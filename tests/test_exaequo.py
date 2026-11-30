from gestion_notes.classement import classer


def test_ex_aequo_ordre_alphabetique():
    etudiants = {"Zoe": [14, 14], "Abena": [14, 14], "Carine": [16, 18]}
    noms = [nom for _, nom, _ in classer(etudiants)]
    assert noms == ["Carine", "Abena", "Zoe"]
