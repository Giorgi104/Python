# დაწერეთ ფუნქცია, რომელიც პარამეტრად მიიღებს ე.წ. camel case ცვლადებს და დააბრუნებს snake case სახით,
# ანუ თუ გადავცემთ ცვლადს
#    firstName დააბრუნებს first_name, name დააბრუნებს ისევ name,
# preferredFirstName დააბრუნებს preferred_first_name, lastName დააბრუნებს
#    last_name და ასე შემდეგ.


def snake(text):
    new = ""
    for x in text:
        if x.isupper():

               new += "_" + x.lower()
        else:
            new += x
    return new.lstrip("_").rstrip("_")




user = input("please insert text:")
k = snake(text=user)
print(k)









