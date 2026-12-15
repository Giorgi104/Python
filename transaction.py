
# დაწერეთ ტრანზაქციის ფუნქცია, რომელსაც გადაეცემა ატრიბუტად ბალანსი და გადასახდელი თანხა, დაუწერეთ დეკორატორი,
# რომელიც საკომისიოს ჩამოაჭრის 1 ლარს და თუ საკმარისი თანხა არ იქნება ანგარიშზე დაუბრუნეთ შეცდომის ტექსტი

def decorator(func):
    def wrapper(x,y):
        total = y +1
        if x >= total:
            return func(x,total)
        else:
            return 'Insufficient funds'
    return wrapper



@decorator
def transaction(balance,bill):
    return f"you have {balance - bill} dollars left"



print(transaction(100,49))
print(transaction(150,99))
print(transaction(80,100))










































