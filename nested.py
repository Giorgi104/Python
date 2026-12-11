import random

from faker import  Faker

def main(num:int)->list:
    students = []
    def generate(k):
        fake = Faker()
        student = {
                 "ID": k,
                     "first_name": fake.first_name(),
                     "last_name": fake.last_name(),
                     "age": random.randint(18,80)
             }
        return student
    for x in range(num):
        students.append(generate(x+1))


    return students

print(main(8))