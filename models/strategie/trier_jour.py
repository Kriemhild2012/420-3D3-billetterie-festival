from typing import override

from models.festival import Festival
from models.strategie.strategie_tri import StrategieTri

class TrierJour(StrategieTri):
	mode = "jour"

	def regrouper(self) -> dict:
		return {
			journee.nom: journee.spectacles
			for journee in self.festival.journees
		}