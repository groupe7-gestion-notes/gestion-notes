from gestion_notes.__main__ import main


def test_verdict_admis_ajourne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;5;6\n", encoding="utf-8")
    main([str(fichier)])
    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].rstrip().endswith("Admis")
    assert lignes[1].rstrip().endswith("Ajourné")
