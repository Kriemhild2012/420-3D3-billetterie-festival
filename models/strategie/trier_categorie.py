from typing import override

from models.festival import Festival
from models.strategie.strategie_tri import StrategieTri

class TrierCategorie(StrategieTri):
    mode = "categorie"

    def regrouper(self) -> dict:
        programme = {}

        for journee in self.festival.journees:
            for spectacle in journee.spectacles:
                programme.setdefault(spectacle.categorie, []).append(spectacle)

        return programme