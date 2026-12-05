age = int(input("Enter your age: "))
if age >= 18:
    print("You are Adult.")
if age < 18:
    print("You are not Adult.")

print("===================================================================================")

num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))

if num1 > 0 and num2 > 0:
    print("both number are greither then 0")
else:
    print("one of the number are smaller then 0")

print("====================================================================================")

num = int(input("enter number:"))
print(num < 10 or num > 50)

print("====================================================================================")

username = input("enter username")
password = input("enter password")
correct_username = "Aleqsandre123"
correct_password = "Shainidze@2011"
print(username == correct_username and password == correct_password)

print("====================================================================================")

exam_point = int(input("enter your exam point"))
if exam_point > 50 and exam_point == 50:
    print("you pass exma")
else:
    print(False)

print("====================================================================================")

num_01 = int(input("enter first number"))
num_02 = int(input("enter second number"))
print("first number > second number:",num_01 > num_02)
print("first number < second number:",num_01 < num_02)
print("first number = second number:",num_01 == num_02)

print("====================================================================================")

temp = int(input("enter temperatur in your siti is C:"))
print("in your cit warm now:",temp > 20 and temp <= 50)

print("====================================================================================")

num01 = int(input("enter your number"))
print(num01 % 2 == 0 and num01 <= 100)

print("====================================================================================")

age_01 = int(input("enter your age:"))
has_ticket = input("have you ticket (yes/no)")
print("you can go in cinema:",age_01 <= 10 and has_ticket == "yes")

print("====================================================================================")

price = int(input("enter product price:"))
club = input("are you club member (yes/no):")

if price <= 100 or club == "yes":
    print("you get Discount")

print("====================================================================================")




