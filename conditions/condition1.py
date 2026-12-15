nombre = int(input("Quel est votre nombre ? : "))
if nombre % 2 == 0 :
    print("Votre nombre est pair")
else :
    print("Votre nombre est impair")

temperature_c1 = float(input("Quel est la temperature ? : "))
temperature_c2 = float(input("Quel est la temperature ? : "))
temperature_c3 = float(input("Quel est la temperature ? : "))
if temperature_c1 > temperature_c2 and temperature_c1 > temperature_c3:
    print(f"Le plus grand est {temperature_c1}")
elif temperature_c2 > temperature_c1 and temperature_c2 > temperature_c3 :
    print(f"Le plus grand est {temperature_c2}")
else : 
    print(f"Le plus grand est {temperature_c3}")