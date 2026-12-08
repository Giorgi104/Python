# დაწერეთ ფუნქცია რომელიც მიიღებს არგუმენტების განუსაზღვრელ რაოდენობას მთელი რიცხვების სახით და დააბრუნებს
#    ორ ლისტს, ერთ ლისტში იქნება გადაცმული არგუმენტებიდან კენტი რიცხვები ხოლო მეორე ლისტში ლუწი რიცხვები


def odd_or_even(*args):
    odd = [x for x in args if x % 2 == 1 ]
    even = [x for x in args if x % 2 == 0]
    return odd,even


k = odd_or_even(1,2,5,6,8,9,7,8,5,6,9,7,8,145)
print(f"This is odd numbers: {k[0]}")
print(f"this is even numbers: {k[1]}")
