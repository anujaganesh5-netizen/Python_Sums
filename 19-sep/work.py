#             Question- 1
# n=int(input("Enter your number1"))
# m=int(input("Enter your number2"))
# sum= n+m
# match sum % 2:
#     case 1:
#         print("Odd")
#     case 2:
#         print("Even")
#             Question- 2
# n = int(input("Enter your number"))
# tens = n // 10
# ones = n % 10
# sum_digits = tens + ones
# prod_digits = tens * ones
# if sum_digits + prod_digits == n:
#     print("Great")
# else:
#     print(n)
#          Question- 3
# consumer = input().lower()
# units = int(input())
# bill = 0
# if consumer == "residential":
#     if units <= 100:
#         bill = units * 3
#     elif units <= 200:
#         bill = 100*3 + (units-100)*5
#     else:
#         bill = 100*3 + 100*5 + (units-200)*7
# elif consumer == "commercial":
#     if units <= 100:
#         bill = units * 5
#     elif units <= 200:
#         bill = 100*5 + (units-100)*7
#     else:
#         bill = 100*5 + 100*7 + (units-200)*10
# else:
#     print("Invalid Consumer Type")
#     exit()
# print("Bill:", bill)
#          Question-4
# distance = int(input("Enter the distance km"))
# if distance <= 5:
#     fare = distance * 10
# elif distance <= 15:
#     fare = distance * 8
# else:
#     fare = distance * 6
#     print("Final Fare:", fare)
#         Question- 5
# a = int(input("Enter your number"))
# b = int(input("Enter your number"))
# c = int(input("Enter your number"))
# if a + b <= c or a + c <= b or b + c <= a:
#     print("Not a valid triangle")
# elif a == b == c:
#     print("Equilateral")
# elif a == b or b == c or a == c:
#     print("Isosceles")
# else:
#     print("Scalene")
#        Question- 6
# n = int(input("Enter your number"))
# if n % 3 == 0 and n % 5 == 0:
#     print("FizzBuzz")
# elif n % 3 == 0:
#     print("Fizz")
# elif n % 5 == 0:
#     print("Buzz")
# else:
#     print(n)
#        Question- 7
# stream = input("Enter Stream ")
# match stream:
#     case "Science":
#         sub = input("Medical or Engineering? ")
#         match sub:
#             case "Medical" | "Engineering":
#                 print(f"Chosen Path: Science → {sub}")
#             case _:
#                 print("Invalid Sub-choice")
#     case "Commerce":
#         sub = input("CA or B Com? ")
#         match sub:
#             case "CA" | "B Com":
#                 print(f"Chosen Path: Commerce → {sub}")
#             case _:
#                 print("Invalid Sub-choice")
#     case "Arts":
#         sub = input("History or Literature? ")
#         match sub:
#             case "History" | "Literature":
#                 print(f"Chosen Path: Arts → {sub}")
#             case _:
#                 print("Invalid Sub-choice")
#     case _:
#         print("Invalid Stream")
#            Question-8
# time = int(input("Enter time (24-hour format): "))
# if 9 <= time < 12:
#     print("Morning Show")
# elif 12 <= time < 16:
#     print("Matinee Show")
# elif 16 <= time < 20:
#     print("Evening Show")
# else:
#     print("Night Show")
#             #   Question- 9
# km = int(input("Enter value in kilometers"))
# choice = int(input("Enter choice 1-Meter, 2-CM, 3-MM, 4-Miles"))
# match choice:
#     case 1:
#         print("Meters:", km * 1000)
#     case 2:
#         print("Centimeters:", km * 100000)
#     case 3:
#         print("Millimeters:", km * 1000000)
#     case 4:
#         print("Miles:", km * 0.621371)
#     case _:
#         print("Invalid Conversion")
#            Question- 10

# mode = input("Enter Payment Mode: ")
# match mode:
#     case "UPI":
#         print("You selected UPI payment")
#     case "Card":
#         print("You selected Debit/Credit Card payment")
#     case "NetBanking":
#         print("You selected Net Banking")
#     case "COD":
#         print("You selected Cash on Delivery")
#     case _:
#         print("Invalid Payment Mode")







