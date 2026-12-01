# Calculateur d'allure - séance 1 
distance_km = 5
temps_min = 23
objectif_min = 20
allure = temps_min / distance_km
allure_objectif = objectif_min / distance_km
ecart = allure - allure_objectif
print("il vous faut gagner", ecart, "min/km")
