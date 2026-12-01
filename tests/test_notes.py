import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)


def test_mention_excellent():
    assert mention(17.99) == "Très bien"
    assert mention(18) == "Excellent"
    assert mention(20) == "Excellent"


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])


def test_moyenne_ponderee():
    assert moyenne([10, 20], [1, 3]) == 17.5


def test_moyenne_ponderee_longueurs_differentes():
    with pytest.raises(ValueError):
        moyenne([10, 20], [1])


@pytest.mark.parametrize(
    ("moyenne_obtenue", "attendu"),
    [
        (9.99, "Ajourné"),
        (10, "Passable"),
        (11.99, "Passable"),
        (12, "Assez bien"),
        (13.99, "Assez bien"),
        (14, "Bien"),
        (15.99, "Bien"),
        (16, "Très bien"),
    ],
)
def test_mentions_aux_bornes(moyenne_obtenue, attendu):
    assert mention(moyenne_obtenue) == attendu
