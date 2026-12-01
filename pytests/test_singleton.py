import pytest

from models.registre import Registre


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

    r1.ajouter("Réservation de Marie")

    assert r2.total() == 1