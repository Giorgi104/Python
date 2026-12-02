# დაწერეთ პროგრამა, რომელიც შექმნის დიქტს, რომელშიც key-ები იქნება 1-დან 10-ის ჩათვლით რიცხვები,
# ხოლო value-ები key-ს შესაბამისი
#    კვადრატები, ანუ {1: 1, 2: 4, 3: 9...}, არ დაწეროთ ხელით, გამოიყენეთ ციკლი


#create empty dictionary

dictionary = dict()

#use for cycle to update it
for x in range(1,11):
    dictionary.update({x:x**2})

print(dictionary)
