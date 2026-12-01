import pytest

from models.registre import Registre
from models.spectacle import Spectacle


@pytest.fixture(autouse=True)
def reinitialiser_registre():
    Registre().vider()

def test_registre_est_un_singleton():
    reinitialiser_registre()

    r1 = Registre()
    r2 = Registre()

    assert r1 is r2


def test_les_deux_references_partagent_les_reservations():
    reinitialiser_registre()

    r1 = Registre()
    r2 = Registre()

    s1 = Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0)

    r1.ajouter("Marie", s1)

    assert r2.total() == 1