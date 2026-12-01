from models.spectacle import Spectacle

def get_billet(type_billet, spectacle : Spectacle):
    if type_billet == "spectacle":
        return spectacle
    # Ajouter d'autres types de billets si nécessaire
    return None