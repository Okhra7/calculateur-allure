# Calculateur d'allure - séance 2
distance_km = float(input("Distance en km : "))
minutes = int(input("Combien de minutes ? "))
sec = int(input("combien de secondes au chrono ? "))
temps_sec = minutes*60 + sec
allure = round(temps_sec / distance_km)

print("votre allure est de",allure//60,"min",allure%60,"s/km")

