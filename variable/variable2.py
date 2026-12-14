#Partie 2
temperature = int(input("Une température en degré : "))
fahrenheit = temperature * 9 / 5 + 32 
print(fahrenheit)

moyenne = 0
nb_temp = 0
for i in range(3):
    resultat = int(input("Une temperature : "))
    moyenne = moyenne + resultat
    nb_temp = nb_temp + 1
print(moyenne / nb_temp)

duree = int(input("Quel est la durée en seconde ? : "))
heure = duree //3600
minute = duree % 3600
minutes = minute // 60
seconde = minute % 60
print(f"Cela fait {heure} Heures , {minutes} minutes et {seconde} secondes")
