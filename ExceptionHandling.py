try: # successful code

    n=int(input("enter the numerical:"))
    d=int(input("Enter the denominator:"))
    result=n/d
    print("The result is: ",result)

except ZeroDivisionError: # error code
    print("Division by 0 is not possible")

except ValueError:
    print("You can give only integer")

finally:
    print("Program Completed")

