# დავალება 1. Countdown Generator
#
# შექმენით გენერატორი ფუნქცია სახელად `countdown(n)`, რომელიც მიიღებს ერთ რიცხვით არგუმენტს და დააბრუნებს რიცხვებს უკუთვლით, `n`-დან 1-ის ჩათვლით.
#
# **მოთხოვნები:**
# 1. ფუნქცია უნდა იყოს გენერატორი და გამოიყენებდეს `yield`-ს.
# 2. გენერატორმა უნდა დაიწყოს გადაცემული რიცხვიდან (`n`).
# 3. ყოველი მომდევნო გამოძახებისას უნდა დააბრუნოს წინა რიცხვზე 1-ით ნაკლები.
# 4. უკუთვლა უნდა დასრულდეს 1-ის ჩათვლით.
# 5. გამოიყენეთ `for` ციკლი გენერატორის შედეგების გამოსატანად.
#
# **მაგალითი:**
#
# ```python
# def countdown(n):
#     # თქვენი კოდი აქ
#
# for number in countdown(5):
#     print(number)
# ```
#
# მოსალოდნელი შედეგი:
#
# ```text
# 5
# 4
# 3
# 2
# 1
# ```


def countdown_generator(n):
    while n >= 1:
        yield n
        n -=1
#second way of making this generator
# def countdown_generator(n):
#     for x in range(n, 0, -1):
#         yield x

k= countdown_generator(5)

for number in range(5):
    print(next(k))









