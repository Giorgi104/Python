# 4. მიმაგრებულ students.csv ფაილიდან წაიკითხეთ ინფორმაცია, გაფილტრეთ Grade-ის მიხედვით შემდეგნაირად:
#    ყველა სტუდენტი, რომელსაც 50-ზე ნაკლები ქულა აქვს შეინახეთ ახალ ფაილში(failed_students.csv)
#    ყველა სტუდენტი, რომელსაც 50-ზე მეტი ქულა აქვს შეინახეთ ახალ ფაილში(passed_students.csv)
#
#    ფაილებიდან ინფორმაციის წასაკითხად და ჩასაწერად აუცილებლად გამოიყენეთ DictReader და DictWriter!
import csv
failed = []
passed = []
headers = ['ID','First Name','Last Name' , 'Grade']
with open('students.csv','r') as k:
    reader = csv.DictReader(k)
    for row in reader:

        if int(row['Grade']) > 50:
            passed.append(row)
        else:
            failed.append(row)

with open('failed_students.csv','w',newline='') as k:
    dict_writer = csv.DictWriter(f=k, fieldnames =headers )
    dict_writer.writeheader()
    dict_writer.writerows(failed)

with open('passed_students.csv','w',newline='') as k:
    dict_writer = csv.DictWriter(f=k, fieldnames =headers )
    dict_writer.writeheader()
    dict_writer.writerows(passed)












