import math
from math import sqrt
a= int (input("Veuillez entrer un nombre ") )
b= sqrt(a)
for i in range(11):
    print("la racine carre et", b)
    c = int(input("Veuillez calcule le racine carre  d'un autre nombre?(1 pour oui,0 pour non):") )
    if c ==1:
        a= int (input("Veuillez entrer un nombre ") )
        b= sqrt(a)
    else:
        print("Merci et aurevoir")
        break
