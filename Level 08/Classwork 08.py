price1 = int(input("enter first product price"))
price2 = int(input("enter second product price"))
if price1 > price2:
    print("first product is expensive")
if price1 < price2:
    print("second product is expensive")
if price1 == price2:
    print("first and second products price is same")


heith = int(input("enter your height in cm"))
if heith >= 170:
    print("you are higher then 170 cm")
else:
    print("you are smaller shet 170 cm")


username = input("enter your username:")
really_username = "aleqsandre"
if username == really_username:
    print(True)
else:
    print(False)


num1 = int(input("enter first number"))
num2 = int(input("enter second numbe"))
if num1 > num2:
    print("number 1 is greither then number 2")
else:
    print(False)


battary = int(input("enter your devace battary"))
if battary <= 20:
    print("your battary is low")
else:
    print("your battary is safe")