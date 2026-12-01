import threading

class Registre():
	_instance = None
	_verrou_initialisation = threading.Lock()

	def __new__(cls):
		with cls._verrou_initialisation:
			if cls._instance is None:
				cls._instance = super(Registre, cls).__new__(cls)
				cls._instance._initialisation()
		return cls._instance

	def _initialisation(self):
		self._verrou = threading.Lock()
		self.reservations: list = []

	def ajouter(self, reservation):
		with self._verrou:
			self.reservations.append(reservation)

	def liste(self):
		with self._verrou:
			return list(self.reservations)

	def total(self):
		with self._verrou:
			return len(self.reservations)

	def vider(self):
		with self._verrou:
			self.reservations.clear()