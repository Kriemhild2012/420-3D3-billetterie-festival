from abc import ABC, abstractmethod

class StrategieTri(ABC):
	def __init__(self, spectacles) -> None:
		self.spectacles = spectacles

	@abstractmethod
	def trier(self):
		pass