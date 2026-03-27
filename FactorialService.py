def factorial1(num):
    if num<0:
        raise ValueError
    elif num==0 or num==1:
        return 1
    else:
        return num*factorial1(num-1)
    
while True:
    try:
        a=int(input("Enter a number to get the factorial: "))
        print("The factorial is:", factorial1(a))
        break

    except ValueError:
        print("Factorial is not for negative numbers")
        
    break