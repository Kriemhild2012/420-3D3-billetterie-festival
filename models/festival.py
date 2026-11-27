from typing import Literal
from models.journee import Journee

class Festival():
	def __init__(self, nom, journees : list[Journee]) -> None:
		self.nom = nom,
		self.journees = journees

	def __str__(self) -> str:
		return f"Festival(nom={self.nom}, journees={self.journees})"