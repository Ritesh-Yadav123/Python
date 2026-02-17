n=int(input("Enter the number "))

try:
    result=100/n
    print(result)
except ValueError:
    print("please enter the number")
else:
    print("your are fine")
    