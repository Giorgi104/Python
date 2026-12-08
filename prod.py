# ოცემულია პროდუქტების ლისტი:
#
#
# filter() ფუნქციის გამოყენებით გაფილტრეთ და გამოიტანეთ პროდუქტები, რომლის ფასი ნაკლებია 100-ზე;
# map() ფუნქციის გამოყენებით გამოიტანეთ ყველა პროდუქტის სახელი და ფასი
# sorted() ფუნქციის გამოყენებით დაასორტირეთ პროდუქტების სია ფასის მიხედვით
# reduce() ფუნქციის გამოყენებით გამოიტანეთ ყველა პროდუქტის ფასების ჯამი
from functools import reduce
products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10}]

less_than_100 = list(filter(lambda product: product["price"] < 100, products))
print(less_than_100)
every_product = list(map(lambda product:(product['name'],product['price']),products))
print(every_product)
sor_lst = list(sorted(products, key=lambda  produt:produt['price']))
#in case we wont it reversed
# sor_lst = list(sorted(products, key=lambda  produt:produt['price'],reverse=True))
print(sor_lst)
total_price = reduce(lambda total ,product:total + product['price'],products,0)
print(total_price)