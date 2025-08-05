# Increasing order finder: 

def N():
    a = int(input("Enter your number: "))
    b = int(input("Enter your number: "))
    c = int(input("Enter your number: "))
    
# 1 case
    if (a>b and a>c):
        print(f"{a} > {b} > {c}")

# 2 case
    elif (a>c and c>b):     
        print(f"{a} > {c} > {b}")

# 3 case      
    elif (b>a and a>c): 
        print(f"{b} > {a} > {c}")
         
# 4 case
    elif (b>c and c>a):
        print(f"{b} > {c} > {a}")
        
# 5 case
    elif (c>b and b>a):
        print(f"{c} > {b} > {a}") 
# 6 case
    elif (c>a and a>b):
        print(f"{c} > {a} > {b}")   

N()