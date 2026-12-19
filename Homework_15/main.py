

import csv

# 3. დაწერეთ ფუნქცია, რომელიც ატრიბუტად მიიღებს რიცხვს, რა რიცხვსაც გადავცემთ, იმდენჯერ შეეკითხება მომხმარებელს
#    სახელს, გვარს და ასაკს. ანუ თუ გადავეცით 3, 3-ჯერ შეეკითხება მომხმარებელს აღნიშნულ ინფორმაციას, ინფუთის
#    საფუძველზე csv ფაილში ჩაწერეთ შესაბამისი ინფორმაცია შემდეგი სახით, მაგალითად:
#
#    ID,first_name,last_name,age
#    1,John,Doe,25
#    2,Alice,White,30
#
#    და ა.შ.
#
#    გამოიყენეთ try, ecxept იმისათვის რომ მომხმარებელმა ასაკის შემოყვანის დროს აუცილებლად ინტეჯერი შემოიყვანოს!
#    ფაილში ჩასაწერად აუცილებლად გამოიყენეთ csv მოდულიდან DictWriter!



def csv_creator(n=3):
    headers =['ID',"first_name","last_name","age"]

    users = []
    for x in range(n):
        name = input('please enter your name:').capitalize()
        last_name = input('please enter your last name:').capitalize()
        while True:
            try:
                age = int(input("Enter age: "))
                break
            except ValueError:
                print("Age must be an integer. Try again!")
        user = {
            "ID": x + 1,
            "first_name": name,
            "last_name": last_name,
            "age": age
        }
        users.append(user)
    with open('persons.csv', 'w',newline='') as k:
        dict_writer = csv.DictWriter(f=k, fieldnames=headers)
        dict_writer.writeheader()
        dict_writer.writerows(users)
    return users

print(csv_creator(1))











