

#ask for number input
number = int(input("Please enter the number:"))
answer = 1
#answer = 1 because any number * 1 gives us same num
try:

    for x in range(number,0,-1):
        answer *= x
#we check for input as 0 and raise the error
    if number <= 0:
        raise ZeroDivisionError
#in case of an 0 as input we give out answer manualy
except ZeroDivisionError:
    print(f"there is no factorial for{number}" )

except ValueError:
    print("your input invalid")

else:
#if there was no errors we give out answer
    print(f"factorial of {number} is {answer}")
#we say goodbye to an user
finally:
    print("thanks for using our program")
