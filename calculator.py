
print("welcome user\n this is python calculator")


# i am using float as input just in case user types in float
a =float(input("please enter first number:\n"))

b = float(input("please enter second number:\n"))

user_input = input("please choose the mathematical action:(* or / or - or +):\n ")

answer = 0

#conditional statments



if user_input =="+":
    answer = a + b
    print(f"{a}+{b}={answer}")

elif user_input =="-":
    answer = a - b
    print(f"{a}-{b}={answer}")

elif user_input =="/":
    if (a and b) != 0:
        answer = a/b
        print(f"{a}/{b}={answer}")
    else:
        print(" you can not divide by 0")
elif user_input =="*":
    answer= a * b
    print(f"{a}*{b}={answer}")

else:
    print("your mathematical input was wrong")



