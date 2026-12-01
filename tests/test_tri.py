from gestion_notes.__main__ import main


def _noms_affiches(capsys):
    sortie = capsys.readouterr().out.splitlines()
    return [ligne.split()[1] for ligne in sortie if ligne.strip() and ligne.split()[0].isdigit()]


def _fichier(tmp_path):
    chemin = tmp_path / "notes.csv"
    chemin.write_text("Zoe;10;12\nAbena;16;18\nMarc;14;14\n", encoding="utf-8")
    return str(chemin)


def test_tri_par_moyenne_par_defaut(tmp_path, capsys):
    main([_fichier(tmp_path)])
    assert _noms_affiches(capsys) == ["Abena", "Marc", "Zoe"]


def test_tri_par_nom(tmp_path, capsys):
    main([_fichier(tmp_path), "--tri", "nom"])
    assert _noms_affiches(capsys) == ["Abena", "Marc", "Zoe"]


def test_tri_par_nom_different_du_tri_par_moyenne(tmp_path, capsys):
    chemin = tmp_path / "n.csv"
    chemin.write_text("Zoe;19;19\nAbena;10;10\n", encoding="utf-8")
    main([str(chemin)])
    assert _noms_affiches(capsys) == ["Zoe", "Abena"]
    main([str(chemin), "--tri", "nom"])
    assert _noms_affiches(capsys) == ["Abena", "Zoe"]
