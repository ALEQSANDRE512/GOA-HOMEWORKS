number = int(input("enter a number: "))
if number > 0:
    print("positive")
elif number < 0:
    print("negative")
else:
    print("zero")



age = int(input("enter your age: "))
if age >= 0 and age <= 12:
    print("child")
elif age >= 13 and age <=17:
    print("teenager")
elif age >= 18 and age <= 60:
    print("adult")
elif age > 60:
    print("senior")



point = int(input("enter your point: "))
if point > 100 or point < 0:
    print("invalid point")
elif point >= 90:
    print("Excellent")
elif point > 70:
    print("Good")
elif point >= 50:
    print("average")
elif point < 50:
    print("fail")



number_1 = int(input("enter first number: "))
number_2 = int(input("enter second number: "))
if number_1 > number_2:
    print("first number is greater")
elif number_1 < number_2:
    print("second number is greater")
else:
    print("both numbers are equal")



temperature = int(input("enter temperature in celsius: "))
if temperature > 30:
    print("hot")
elif temperature >= 15 and temperature <= 30:
    print("warm")
elif temperature >= 0 and temperature <15:
    print("cold")
else:
    print("freezing")



password = "Shainidze@2011"
user_password = input("enter your password: ")
if user_password == password:
    print("correct password")
elif user_password != password and user_password > 5:
    print("incorrect password")
else:
    print("password is too short")



