from flask import Flask, render_template, request
from models.festival import Festival
from models.spectacle import Spectacle
from models.journee import Journee
from models.strategie.strategie_tri import MODES_TRI, selectionner_strategie

app = Flask(__name__)

# --- Données de départ ---
# Vous remplacerez ces structures par vos propres classes au fil des stories.

spectacle_1_vendredi = Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0)
spectacle_2_vendredi = Spectacle("DJ Soleil", "Grande Scène", "22h00", "électro", 5, 40.0)
spectacle_3_vendredi = Spectacle("Trio Harmonie", "Scène Jazz", "18h00", "jazz", 3, 35.0)

spectacle_1_samedi = Spectacle("Voix du Fleuve", "Grande Scène", "20h00", "folk", 5, 50.0)
spectacle_2_samedi = Spectacle("Quatuor Montréal", "Scène Classique", "17h00", "classique", 4, 55.0)
spectacle_3_samedi = Spectacle("Rythmes du Monde", "Scène Jazz", "21h00", "world", 3, 38.0)

spectacle_1_dimanche = Spectacle("Grand Finale", "Grande Scène", "21h00", "pop", 5, 60.0)
spectacle_2_dimanche = Spectacle("Jazz Fusion Session", "Scène Jazz", "16h00", "jazz", 3, 35.0)
spectacle_3_dimanche = Spectacle("Acoustic Corner", "Scène Émergence", "14h00", "folk", 2, 25.0)

journee_vendredi = Journee("Vendredi", [spectacle_1_vendredi, spectacle_2_vendredi, spectacle_3_vendredi])
journee_samedi = Journee("Samedi", [spectacle_1_samedi, spectacle_2_samedi, spectacle_3_samedi])
journee_dimanche = Journee("Dimanche", [spectacle_1_dimanche, spectacle_2_dimanche, spectacle_3_dimanche])

FESTIVAL = Festival("Festival Montréal en Fête", [journee_vendredi, journee_samedi, journee_dimanche])


@app.route("/")
def accueil():
    tri_demande = request.args.get("tri", "jour")
    strategie = selectionner_strategie(tri_demande, FESTIVAL)
    programme = strategie.regrouper()

    return render_template(
        "accueil.html",
        festival=FESTIVAL,
        programme=programme,
        tri=strategie.mode,
        modes=MODES_TRI,
    )


if __name__ == "__main__":
    spectacle_4_vendredi = Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0)
    print(spectacle_4_vendredi.__eq__(spectacle_1_vendredi))

    app.run(debug=True)