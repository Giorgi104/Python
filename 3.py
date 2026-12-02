#დააგენერირეთ 20 ელემენტიანი რიცხვების სია, რომელიც შევსებული იქნება -50 დან 50-მდე შემთხვევითი
# რიცხვებით და შექმენით მეორე
#სია, რომელიც პირველი სიიდან იქნება შევსებული მხოლოდ ლუწი რიცხვებით და დაბეჭდეთ ორივე სია.
import random

# creating an empty list
my_list = [ ]

# choosing 20 random numbers in range of -50 to 51 and appending it to a list
for x in range(20):
    my_list.append(random.choice (range (-50, 51)))

#using list comperhension we check for even numbers in our list and adding it to even numbers list
even_numbers = [x for x in my_list if x % 2 ==0 ]

#we have output
print(f"this the list of your random numbers:\n"
      f" {my_list}")

print(f" this is every even number in your random list:\n"
      f" {even_numbers}")
