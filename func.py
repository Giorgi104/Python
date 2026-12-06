# დაწერეთ ფუნქცია, რომელიც პარამეტრად მიიღებს მომხმარებლის მიერ შეყვანილ
# ტექსტს და ამ ტექსტში დათვლის რამდენი სიმბოლო იყო მაღალ რეგისტრში შეყვანილი
# და ასევე ამ ტექსტს გადააქცევს uppercase-ად ანუ მაღალ რეგისტრში დააბრუნებს,
# მაგალითად, მომხმარებელმა თუ შეიყვანა ტექსტი Hello woRld, ფუნქციამ უნდა დააბრუნოს
# რომ 2 დიდი ასოა ამ ტექსტში და ეს ტექსტი აქციოს HELLO WORLD-ად.


def func(text):
    count = 0
    for x in text:
        if x.isupper():
            count += 1
    return text.upper(), count


user = input("please enter text:")

k = func(text=user)
print(f"Here is your text:\n{k[0]}")
print(f"Count of uppercase characters in your text was:{k[1]}")
