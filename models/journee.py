from typing import Literal
from models.spectacle import Spectacle

class Journee():
	def __init__(self, nom : Literal["Vendredi", "Samedi", "Dimanche"], spectacles : list[Spectacle]) -> None:
		self.nom = nom,
		self.spectacles = spectacles