# 1. მოცემულია პროდუქტების ლისტი:
# ა. დაბეჭდეთ ყველა პროდუქტის დასახელება
# ბ. გამოითვალეთ ყველა პროდუქტის ღირებულების ჯამი(ანუ პროდუქტის ფასი უნდა გაამრავლოთ რაოდენობაზე და დააჯამოთ)


products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]
total = 0

print('you are shopping for:')
for product in products:
    for x in product:
        print(x)

print("your payment for each item is:")
for product in products:
    for x in product:
        price = product[x]["price"]
        quantity  = product[x]["quantity"]
        items = price * quantity
        print(f"price of an {x} is {items}")
        total +=items

print("your total payment is:\n"f"{total}")












