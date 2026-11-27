from typing import override

from models.strategie.strategie_tri import StrategieTri

class trierCategorie(StrategieTri):
	def __init__(self, spectacles) -> None:
		super().__init__(spectacles)

	def trier(self):
		tries = sorted(self.spectacles, key=lambda f: str(f["categorie"]))
        return tries