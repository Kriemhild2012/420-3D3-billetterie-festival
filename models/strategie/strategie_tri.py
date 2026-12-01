from abc import ABC, abstractmethod

class StrategieTri(ABC):
    mode = ""

    def __init__(self, festival) -> None:
        self.festival = festival

    @abstractmethod
    def regrouper(self) -> dict :
        pass


def selectionner_strategie(mode: str, festival):
    
    from models.strategie.trier_categorie import TrierCategorie
    from models.strategie.trier_jour import TrierJour
    from models.strategie.trier_scene import TrierScene

    strategies = {
        "jour": TrierJour,
        "scene": TrierScene,
        "categorie": TrierCategorie,
    }

    classe = strategies.get(mode, TrierJour)
    return classe(festival)


MODES_TRI = {
    "jour": "Par jour",
    "scene": "Par scène",
    "categorie": "Par catégorie",
}