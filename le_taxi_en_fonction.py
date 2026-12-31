def prix_course(compteur, heure):
    if compteur < 0 or heure < 0 or heure >23 :
        return "Erreur !!"
    elif heure >= 6 and heure < 20 :
        return compteur
    else :
        return compteur * 1.5

assert prix_course(10, 10) == 10, "Incorrecte"
print("Correcte")
assert prix_course(10, 20) == 16.0, "Incorrecte"
print("Correcte")
assert prix_course(10, 5) == 15.0, "Incorrecte"
print("Correcte")


