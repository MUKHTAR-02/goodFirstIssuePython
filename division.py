try:
    a=int(input("Enter the first number "))
    b=int(input("Enter the second number "))
    if b==0:
        raise ZeroDivisionError
    print(int(a / b))
except ZeroDivisionError:
    print("Division by zero is not defined")
