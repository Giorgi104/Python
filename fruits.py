# დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება ხილის სახელს, მანამ სანამ, მომხმარებელი არ შეიყვანს სიტყვას stop,
#    ამის შემდეგ გამოიტანეთ დიქტის სახით ხილის დასახელება და ველიუ იქნება რამდენჯერაც შეიყვანა ეს ხილი, მაგალითად:
#
#    Enter your favorite fruit: banana
#    Enter your favorite fruit: apple
#    Enter your favorite fruit: banana
#    Enter your favorite fruit: stop
#
# შედეგი:
#
# {'banana': 2, 'apple': 1}
from kk import number

#i create empty dictionary
fruit_dictionary = dict()

#this first version uses an empty list
#fruit_list = []
# while True:
#      #ask for input and give instruction on how to turn off program
#     print("type 'stop' to finish the input process:")
#     fruit = input("Enter your favorite fruit:").lower()
        #if input is not stop command then we add fruit to empty list
#     if fruit != "stop":
#
#         fruit_list.append(fruit )
#if input is stop  we count certain occurances of fruit in a list
#     if fruit == "stop":
#         for x in fruit_list:
# we save the number of times the fruit is in a list
#             numbers = fruit_list.count(x)
# we update our dictionary with keyes and values
#             fruit_dictionary.update({x:numbers})
#
#finally before stopping the program we give  user final dictionary
# with fruits and how many times they were mentioned
#         print(fruit_dictionary)
#         break

#second approach uses same empty dictionary
while True:
    #we ask user for input and inform how to escape the program
    print("type 'stop' to finish the input process:")
    fruit = input("Enter your favorite fruit:").lower()
    #if input is not stop command then we execute the code,this way stop will not be added to our dictionary
    if fruit != "stop":
        #we check if fruit already exists in a dictionary
        if fruit in fruit_dictionary:
            #we search for the key of that fruit and save it as a number variable
            number = fruit_dictionary[fruit]
            #because the name of the fruit has been repeated in input we take first number variable
            #and increase it by 1
            fruit_dictionary.update({fruit:number+1})

        else:
            #in case the fruit is being mentioned for the first time number is set to 1
            number = 1
            #we update the dictionary and set its key to 1 because this is the first time fruit was mentioned
            fruit_dictionary.update({fruit:number})
    #if user types in stop first we print the dictionary and then end the cycle
    elif fruit == "stop":
        print(fruit_dictionary)
        break








