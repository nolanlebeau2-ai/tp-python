temperature = float(input("Quel est la température de la salle ? : "))
humidite = float(input("Quel est le pourcentage d'humidité ? : "))
if 19<= temperature <= 24 and 40 <= humidite <= 60 :
    print("La salle est confortable")
if not 19 <= temperature <= 24 and 40 <= humidite <= 60 : 
    print("La cause est la température")
if 19 <= temperature <= 24 and not  40 <= humidite <= 60 :
    print("La cause est l'humidité")
if not 19<= temperature <= 24 and not 40 <= humidite <= 60 :
    print("Les deux sont en cause")

annee = int(input("Entrez l'année de votre choix : "))
if (annee % 4 == 0 and not annee % 100 == 0) or annee % 400 == 0 :
    print("L'année est bissextile")
else : 
    print("L'année n'est pas bissextile")