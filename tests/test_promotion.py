from gestion_notes.__main__ import main


def test_statistiques_promotion(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;5;6\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr().out
    assert "Moyenne de la promotion : 9.25" in sortie
    assert "Taux de réussite : 50%" in sortie
