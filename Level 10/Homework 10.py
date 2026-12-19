number = int(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


print("==========================================================================")


age = int(input("Enter your age: "))

if age <= 12:
    print("Child")
elif age <= 17:
    print("Teenager")
elif age <= 60:
    print("Adult")
else:
    print("Senior")


print("==========================================================================")


score = int(input("Enter your exam score (0-100): "))
if score > 100 and score < 0:
    print("invalid score")
elif score >= 90:
    print("Excellent")
elif score >= 70:
    print("Good")
elif score >= 50:
    print("Average")
else:
    print("Failed")


print("==========================================================================")


first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))

if first_number > second_number:
   print("First number greater")
elif second_number > first_number:
    print("Second is greater")
else:
    print("Equal")


print("==========================================================================")


temperature = int(input("Enter the temperature in Celsius: "))

if temperature > 30:
    print("Hot")
elif temperature >= 15:
    print("Warm")
elif temperature >= 0:
    print("Cold")
else:
    print("Freezing")


print("==========================================================================")


correct_password = "12345"
password = input("enter your password: ")

if password == correct_password:
    print("correct password")
elif password != correct_password and password >= 5:
    print("wrong password")
else:
    print("password is to short")


print("==========================================================================")


num = int(input("enter your number: "))

if num % 2 == 0 and num % 5 == 0:
    print("Divisible by both")
elif num % 2 == 0:
    print("Divisible by 2")
elif num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible")


print("==========================================================================")


weekday = input("enter your weekday: ")

if weekday == "monday":
    print("Start of the week")
elif weekday == "friday":
    print ("Almost Weekend")
elif weekday == "saturday" or weekday == "sunday":
    print("weekend")
else:
    print("weekday")


print("==========================================================================")


number_1 = int(input("enter first number: "))
number_2 = int(input("enter second number: "))
operator = input("choose one math operation (+ - * / ): ")

if operator == "+":
    print(number_1 + number_2)
elif operator == "-":
    print(number_1 - number_2)
elif operator == "*":
    print(number_1 * number_2)
elif operator == "/":
    print(number_1 / number_2)
else:
    print("invalid operator")


print("==========================================================================")


age1 = int(input("enter your age: "))
drivers_license = input("you have driver license? (yes/no): ")

if age1 >= 18 and drivers_license == "yes":
    print("you can drive")
elif age1 >=18 and drivers_license == "no":
    print("you need driver license for drive")
else:
    print("you are young")


print("==========================================================================")



