first = int(input("please enter the number"))

second = int(input("second number"))

third = int(input("third number"))

if first == second or second == third or first == third:
    print("enter different number")

elif first>second<third:
    print(f"{first} number is the highest input")

elif first<second>third:
    print(f"{second} number  is the highest input")

else:
    print(f"{third} number is the highest input")



