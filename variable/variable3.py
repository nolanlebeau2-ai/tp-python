capteur_a = 18.2
capteur_b = 24.7
capteur_intermediaire = 0
capteur_intermediaire = capteur_a
capteur_a = capteur_b
capteur_b = capteur_intermediaire
print(capteur_a,capteur_b)

capt_a = 18.2
capt_b = 24.7
capt_a, capt_b = capt_b, capt_a
print(capt_a, capt_b)