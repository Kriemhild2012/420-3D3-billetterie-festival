from models.strategie.strategie_tri import StrategieTri
from models.festival import Festival

class MoteurTrie():

    def __init__(self, strategie : StrategieTri, mode : list[str], festival : Festival) -> None:
        self._strategie = strategie
        self._spectacles = self.charger_spectacles(festival)

    def charger_spectacles(self, festival : Festival) -> dict:
        return {j.nom : j.spectacles for j in festival.journees}

    def recommender(self, n: int = 10):
        return self._strategie(self._spectacles).trier()[:n]