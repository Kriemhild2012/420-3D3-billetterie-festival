from typing import override

from models.festival import Festival
from models.strategie.strategie_tri import StrategieTri

class TrierScene(StrategieTri):
    mode = "scene"

    def regrouper(self) -> dict:
        programme = {}

        for journee in self.festival.journees:
            for spectacle in journee.spectacles:
                programme.setdefault(spectacle.scene, []).append(spectacle)

        return programme