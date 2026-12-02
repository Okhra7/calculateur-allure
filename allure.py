# Calculateur d'allure - séance 2
distance_km = float(input("Distance en km : "))
chrono = input("Quel est votre chrono ? format 'min:ss' : ")
minutes, secondes = chrono.split(":")
minutes = int(minutes)
secondes = int(secondes)
temps_sec = minutes*60 + secondes
allure = round(temps_sec/distance_km)
vitesse = round((distance_km*3600)/temps_sec, 1)

print("votre vitesse est de", vitesse,"km/h", "et votre allure est de", allure//60,"min",allure%60,"s/km")

