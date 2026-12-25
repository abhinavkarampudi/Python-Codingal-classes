password = input("Enter the password")

if password == "Python123":
    print("Access Granted")
else:
    print("Not granted")

age = int(input("Enter your Age:"))

if age == 13:
    print("You are a child")
if age<=13 and age<=19:
    print("You are a teenager")
else:
    print("You are an adult")

number = int(input("Enter your Number:"))

if number%2==0:
    print(number,"Is an even number")
else:
    print(number,"is an odd number")