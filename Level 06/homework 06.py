num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num1> num2:
    print(f"{num1} is greater than {num2}")
if num1< num2:
    print(f"{num1} is less than {num2}")
if num1 == num2:
    print(f"{num1} is equal to {num2}")

print("===============================================================================================================================")

age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
if age < 18:
    print("You are not eligible to vote.")

print("===============================================================================================================================")

password = input("Enter your password: ")
correct_password = "secure123"
if password == correct_password:
    print(True)
if password != correct_password:
    print(False)

print("===============================================================================================================================")

temperature = int(input("Enter the temperature in Celsius in your city: "))
if temperature < 0:
    print("in your city watter is freezing.")
if temperature > 0:
    print("in your city watter is not freezing.")

print("===============================================================================================================================")

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))  
number3 = int(input("Enter the third number: "))
if number1 > 50:
    print(True)
if number2 > 50:
    print(True)
if number3 > 50:
    print(True)

if number1 < 50:
    print(False)
if number2 < 50:
    print(False)
if number3 < 50:
    print(False)

print("===============================================================================================================================")

num01 = int(input("Enter the first number: "))
num02 = int(input("Enter the second number: "))
if num01 != num02:
    print(f"{num01} is not equal to {num02}")
if num01 == num02:
    print(f"{num01} is equal to {num02}")

print("===============================================================================================================================")

score = int(input("Enter your score: "))
if score >= 50 and score <= 100:
    print("You passed the exam.")
if score < 50  and score >= 0 and score <= 100:
    print("You failed the exam.")

print("===============================================================================================================================")

isstudent = input("Are you a student? (yes/no): ")
hashomework = input("Do you have homework? (yes/no): ")
if isstudent == "yes" and hashomework == "yes":
    print(True)
if isstudent == "yes" and hashomework == "no":
    print(False)
if isstudent == "no" and hashomework == "yes":
    print(False)
if isstudent == "no" and hashomework == "no":
    print(False)

print("===============================================================================================================================")
# THK for attention