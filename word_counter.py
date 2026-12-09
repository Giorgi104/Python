

# დაწერეთ ფუნქცია, რომელსაც პარამეტრად გადაეცემა მომხმარებლის მიერ შეყვანილი წინადადება და ამ წინადადებაში დაითვლის სიტყვებს
#    და დიქტის სახით დააბრუნებს თუ რომელი სიტყვა რამდენჯერ არის
# მაგ: "This is a test. This test is fun." --> დააბრუნებს დიქტის
#    შემდეგი სახით: {'this': 2, 'is': 2, 'a': 1, 'test': 2, 'fun': 1} უნდა იყოს
# insensitive (ანუ დიდ და პატარა ასოებს არ უნდა
#    ჰქონდეს მნიშვნელობა!)
#

import string


def counter(text):
    for char in string.punctuation:
        text = text.replace(char, " ")
    words = {}


    for x in text.split():
        a=text.count(x)
        words.update({x:a})


    return words


user_input = input("please enter text:").lower()
k = counter(text=user_input)
print(k)
print(k)








