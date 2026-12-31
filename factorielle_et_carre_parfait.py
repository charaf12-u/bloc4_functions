# ==> 

def factorielle(n) :
    s = 1
    for i in range(1 , n+1) :
        s *= i
    return s



def est_carre_parfait(nombre) :
    if nombre % 2 != 0 :
        return True
    return False

print(factorielle(5))
print(factorielle(0))
print(est_carre_parfait(49))
print(est_carre_parfait(50))