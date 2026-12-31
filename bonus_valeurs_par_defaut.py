def calcul_total(prix, remise=0, frais=5) :
    return (prix - (prix * remise / 100)) + frais


print(calcul_total(100))
print(calcul_total(100, 10))
print(calcul_total(200, frais=0))