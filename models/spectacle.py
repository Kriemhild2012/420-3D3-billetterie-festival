from typing import Literal

class Spectacle():
	def __init__(self, nom : str, scene : str, heure : str, categorie : str, places : int, prix_base : float, statut : Literal["disponible", "complet"] = "disponible") -> None:
		self.nom = nom,
		self.scene = scene,
		self.heure = heure,
		self.categorie = categorie,
		self.places = places,
		self.prix_base = prix_base,
		self.statut = statut

	def __repr__(self) -> str:
		return f"Spectacle(nom={self.nom}, scene={self.scene}, heure={self.heure}, places={self.places}, prix_base={self.prix_base}, statut={self.statut})"

	def __eq__(self, value: object, /) -> bool:
		if not isinstance(value, Spectacle):
				return NotImplemented
		return self.nom == value.nom and self.heure == value.heure

