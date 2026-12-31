# ==> fun calcule prix de taxi 
def prix_course (compteur, heure) :
    if compteur <= 0 or heure <= 0 or heure > 23 :
        return "valeur not valid"
    else :
        if heure >= 20 or heure < 6 :
            return f"prix = {compteur * 1.5}"
    return f"prix = {compteur}" 


print(prix_course(0, 19))
print(prix_course(10, -19))
print(prix_course(10, 19))
print(prix_course(10, 20))
print(prix_course(10, 5))