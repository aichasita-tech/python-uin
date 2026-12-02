# TP1 : moyenne pondérée d'un module et décision.
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6

module = "Programmation Python"
note_cc = 13.5
note_projet = 16
note_examen = 11

moyenne = note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN
statut = "validé" if moyenne >= 10 else "non validé"

print("Module :", module)
print("Moyenne pondérée :", round(moyenne, 2), "/ 20")
print("Le module est", statut)
