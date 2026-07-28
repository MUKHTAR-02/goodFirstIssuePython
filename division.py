a=int(input("Enter first number "))
b=int(input("Enter second number "))
try:
    division=a/b
except ZeroDivisionError:
    print("You can not divide by zero")
else:
    print(int(division))
