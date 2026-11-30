


try:
    #we will ask for number input
    num_1 = float(input('please enter a number:'))
    num_2 = float(input("please enter 2nd number:"))

    answer = num_1 / num_2

#we will catch the value error and give back feedback
except ValueError:
    print("Your input was wrong")

#we will catch if user tries to divide by 0
except ZeroDivisionError:
    print("Division by 0 is not allowed.")
#we will catch any unexcpected errors here
except Exception:
    print('Oooops something went wrong.')
#if there is no errors we will be able to give the user answer
else:
    print(f"{num_1}/{num_2}={answer}")
#no matter if error occours or not we will inform user about program being finished
finally:
    print("Program has finished")



