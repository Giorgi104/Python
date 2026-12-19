# 2. თანდართულ ფაილში "persons.txt" მოცემულია ადამიანების სია შემდეგი ფორმატით:
#    სახელი და გვარი, ასაკი, ქალაქი
#
#    Evelyn Cook, 75, Nixonland
#    Dr. Briana Davidson, 22, South Hunterside
#    ...
#    ...
#
#    თქვენი დავალებაა არსებული ფაილიდან წაიკითხოთ ინფორმაცია, შექმნათ ორი ახალი ტექსტური ფაილი (.txt გაფართოებით), ერთ ფაილში
#    ჩაწერეთ ყველა პიროვნება რომლის ასაკი ნაკლებია 50-ზე, ხოლო მეორე ფაილში ჩაწერეთ ყველა პიროვნება, რომლის ასაკი მეტია 50-ზე,
#    ფორმატი დაცული უნდა იყოს ისეთი სახით, როგორიც არის ორიგინალ "persons.txt" ფაილში ანუ თითო პიროვნება თითო ხაზზე!

overage=[]




file_persons = "persons.txt"
def seperator(file = file_persons):
    overage = []
    under_age = []

    with open(file, 'r') as k:
        people = k.readlines()
        for x in people:
            person = x.split(',')
            age = int(person[1].strip())
            if age >= 50:
                overage.append(x)
            else:
                under_age.append(x)
    def text_write():
        with open('over50.txt','w') as k:
            k.writelines(l for l in overage)
        with open('under50.txt','w') as k:
            k.writelines(l for l in under_age)


    text_write()
    return overage,under_age


print(seperator())