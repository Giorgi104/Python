print('Hello welcome to a BMI calculator:')

#gets  users weight and height input.
# I am using float because we  will be getting floats as inputs
weight_input = float(input("Please enter your body weight in kg:"))
height_input = float(input("Please enter your height in meters"))

#calculates the users bmi
BMI = weight_input/(height_input**2)
#the start of conditional sentences to give user output based on data
#checks if bmi is less than 19
if BMI<19:
    print(f"you are underweight ")
#checks if the bmi is between 19 and 25
elif 19<=BMI<=25:
    print(f"you are normal weight")
#last sentence, it means that if bmi is more than 25 it will be activated
else:
    print("you are overweight ")






