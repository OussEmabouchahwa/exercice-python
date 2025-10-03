import random
a= int (input("Enter a number a: ") )
b= int (input("Enter a number b: ") )
operation= random.choice(['+','-','*','/'])
if operation=='+':
    print ("l'operation est ",operation)
    print(a+b) 
elif operation=='-':
    print ("l'operation est ",operation)
    print(a-b)     
elif operation=='*':
    print ("l'operation est ",operation)
    print(a*b)
elif operation=='/':
    print ("l'operation est ",operation)

    if b!=0:
        print(a/b)
    else:
        b= int (input("Enter a number b deferent de 0 : ") )
        
