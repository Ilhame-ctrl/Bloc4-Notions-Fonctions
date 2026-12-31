def factorielle(n):
    produit = 1 
    for i in range(1,n+1):
         produit *= i
    return produit    
def est_carre_parfait(N) : 
    for i in range(1,N+1):
        if N == i * i :
            print("True") 
            return 
    print("False") 
print(factorielle(5))  
est_carre_parfait(100)   
