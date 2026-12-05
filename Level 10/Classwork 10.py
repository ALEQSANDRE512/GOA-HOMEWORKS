age = int(input("Enter your age: "))
if age >= 18:
    print("You are Adult.")
if age < 18:
    print("You are not Adult.")




num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))

if num1 > 0 and num2 > 0:
    print("both number are greither then 0")
else:
    print("one of the number are smaller then 0")




num = int(input("enter number:"))
print(num < 10 or num > 5)




password = input("enter password")
correct_password = "Shainidze@2011"
if password == correct_password:
    print("your password is correct")
else:
    print("your password is incorrect")





age_1 = int(input("enter your age:"))
student_card = input("do you have a student card (yes/no):")

if age_1 <= 18 and student_card == "yes":
    print("you get Discount")
else:
    print("you don't get Discount")