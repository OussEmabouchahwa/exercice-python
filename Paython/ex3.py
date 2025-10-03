a= input("Enter a number a: ")
b= input("Enter a number b: ")

#(if a>b:
 #   print("a is greater than b")
#else:
 #   print("b is greater than a")    
#)
def max(a, b):
    if a > b:
        return a    
    else:
        return b    

print ("le max est ", max (a,b))