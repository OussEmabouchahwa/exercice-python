a= int (input("Enter a number a: ") )
def paire(n):
    if n % 2 == 0:
        return True
    else:
        return False
    
if paire (a):
    print("le nombre est paire")
else :
    print("le nombre est impaire")