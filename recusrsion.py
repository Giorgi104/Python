# დაწერეთ რეკურსიული ფუნქცია, რომელსაც პარამეტრად გადაეცემა რიცხვი და
# დააბრუნებს 1-დან ამ რიცხვის ჩათვლით ყველა რიცხვის ჯამს



def something(num):
    if num <1:
        return 'enter positive number'
    if num == 1:
        return 1
    return num + something(num - 1)


k= something(325)
print(k)









