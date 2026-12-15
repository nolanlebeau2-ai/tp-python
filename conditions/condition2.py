temperature = float(input("Quel est la température ? : "))
if temperature < 0 :
    print("GEL")
elif temperature >= 0 and temperature <= 25 :
    print("Normal")
elif temperature > 25 and temperature <= 35 :
    print("Chaud")
else :
    print("Canicule")


batterie = int(input("Quel est votre pourcentage de batterie ? : "))
if batterie >= 80 and batterie <=100 :
    print("Batterie Pleine")
elif batterie >= 30 and batterie < 80 :
    print("Batterie Moyenne")
elif batterie >= 10 and batterie < 30 :
    print("Batterie Faible")
elif batterie >= 0 and batterie < 10 :
    print("Batterie Critique")
else :
    print("Valeur invalide")