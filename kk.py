#1. შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია,
# გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!
#numbers list
numbers = [ 5, 25, 35, 98, 55, 65, 23, 75, 45]
#establish the sum of the numbers as 0
sum_of_numbers = 0

#using for cycle to calculate the sum of the numbers in the list
for number in numbers:
    sum_of_numbers += number

#dividing sum of the numbers on the length of the list to calculate the average
average = sum_of_numbers / len(numbers)

#printing results
print(f'this is the sum of your numbers :{sum_of_numbers}')
print(f"this is the average of your numbers: {average}")
















