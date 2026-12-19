#
#
# 1. დაწერეთ პროგრამა, რომელიც მომხმარებელს უსასრულოდ შეეკითხება ჯერ სახელს, შემდეგ გვარს და რაიმე ფაილში ჩაწერს
#    სახელს და გვარს ერთ ხაზზე თავისი ნუმერაციით, ყველა ახალი სახელი და გვარი უნდა იყოს ახალ ხაზზე ჩაწერილი, მაგალითად:
#
#    Enter your first name: Otar
#    Enter your last name: Tumanishvili
#    Enter your first name: Nika
#    Enter your last name: Papaskiri
#    Enter your first name: stop
#
#    ფაილში უნდა ჩაიწეროს შემდეგი სახით:
#    1. Otar Tumanishvili
#    2. Nika Papaskiri
#
#
#    პროგრამა ჩერდება იმ შემთხევაში, თუ მომხმარებელმა სახელის ადგილას შეიყვანა სიტყვა stop








def user_input():
    users = []
    counter = 1
    while True:
        first_name = input('please enter your first name:').capitalize()
        if first_name == "Stop":
            break
        last_name = input("please enter your last name:").capitalize()



        user =f"{counter}. {first_name} {last_name}"
        users.append(user)
        counter +=1

    def text_write():
        try:
            with open('users.txt', 'x') as k:
                k.writelines(f"{x}\n" for x in users)

        except FileExistsError:
            with open('users.txt','w') as k:
                k.writelines(f"{x}\n" for x in users)

    text_write()
    return users



k = user_input()
print(k)