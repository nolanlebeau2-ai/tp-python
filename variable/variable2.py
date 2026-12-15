#Partie 2
'''
temperature = float(input("Une température en degré : "))
fahrenheit = temperature * 9 / 5 + 32 
print(fahrenheit)

moyenne = 0
nb_temp = 0
for i in range(3):
    resultat = int(input("Une temperature : "))
    moyenne = moyenne + resultat
    nb_temp = nb_temp + 1
print(moyenne / nb_temp)
'''

duree = int(input("Quel est la durée en seconde ? : "))
ans = duree // 31536000
reste = duree % 31536000
jour = reste // 86400
reste = reste % 86400
heure = reste // 3600
reste = reste % 3600
minutes = reste // 60
seconde = reste % 60

print(f"Cela fait {ans} ans, {jour} jours, {heure} heures, {minutes} minutes et {seconde} secondes.")


