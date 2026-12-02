
# მოცემულია სია:
from pip._internal import index

#(სახელი, გვარი, ასაკი)

persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

#დაწერეთ უსასრულო ციკლი, რომელშიც მომხმარებელს ჰკითხავთ სახელს, თუ სახელი იქნება მოცემულ სიაში, შემდეგ ჰკითხეთ გვარი და გვარიც თუ იქნება,
#დაბეჭდეთ მისი ასაკი, ხოლო თუ არ იქნება სახელი დაბეჭდეთ რომ არ არის მოცემული სახელი, შესაბამისად გვარი აღარ ჰკითხოთ, ანალოგიურად
#მოიქეცით გვარის კითხვის შემთხვევაშიც. ციკლი უნდა გაჩერდეს იმ შემთხვევაში თუ მომხმარებელი შემოიყვანს სიტყვას "stop".





#start the cycle
while True:
# input of name
    name = input("Please enter the name (or stop): ").capitalize()
#establish exit from program
    if name.capitalize() == "stop":
        break
#we check for name in tuples list
    for person in persons:

        #if name exists in our list we will ask for last name input and stop the cycle if not we continue program
        if name == person[0]:

            last_name = input("Please enter last name: ").capitalize()
            break
    else:
        print("user not found")
        continue
#check if input name and last name both match to a person in list and print results and escape from for loop
    for person in persons:
            if name == person[0] and last_name == person[1]:
                print(f"Found: Welcome {person[0]} {person[1]}")
                print("Age:", person[2])
                break
    else:
            print("user not found")


