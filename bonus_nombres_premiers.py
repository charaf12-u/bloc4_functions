def est_premier(n):
    if n < 2:
        return False
    # for i in range(2, int(sqrt(n)) + 1):
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def compter_premiers(limite):
    count = 0
    for n in range(2, limite):
        if est_premier(n):
            count += 1
    return count

print(est_premier(7)) 
print(est_premier(10))  
print(compter_premiers(10))  