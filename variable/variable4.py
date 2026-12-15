a = input("Premier nombre : ")
b = input("Second nombre : ")
print(a + b)

#Le problème vient de input qui renvoie toujours une chaine de caractère (str) alors cela colle les deux variables; 
#Pour contrer cela il aurait fallut mettre (int) ou  (float) avant le input


#Petit plus
nom = (input("Quel est votre nom ? : "))
age = int(input("Quel est votre age ? : "))
maladie = (input("Etes-vous malade ? :")).lower().strip()
if maladie == "oui" : 
    Nmaladie = (input("Quel est votre maladie ? : ")).lower().strip()
    if Nmaladie == "cancer" : 
        age = age + 2
        print(f"{nom} votre age de mort est de {age} ans !")
    elif Nmaladie == "tumeur" : 
        age = age + 3
        print(f"{nom} votre age de mort est de {age} ans !")
    elif Nmaladie == "tuberculose" : 
        age = age + 1
        print(f"{nom} votre age de mort est de {age} ans !")
    else :
        print("Vous ne devriez pas mourir bientôt")
else : 
    print("Vous êtes en bonne santé, bonne continuation !")









    