# ჩავთვალოთ რომ გვაქვს აპარატი, რომელშიც უნდა გადავიხადოთ რაღაც სერვისის გადასახადი, რომლის ღირებულებაც არის 50 ლარი,
# ხოლო აპარატი იღებს მხოლოდ 5, 10 და 20 ლარიან კუპიურებს და გვიბრუნებს ასევე ხურდას.
#
# დაწერეთ პროგრამა, რომელიც ბეჭდავს გადასახადი თანხის ოდენობას, შემდეგ მომხმარებელს სთხოვს მოათავსოს კუპიურა, თუ კუპიურა არ არის ვალიდური,
# დაბეჭდოს რომ შეიტანოს ვალიდური კუპიურა. თუ კუპიურა ვალიდურია, დაბეჭდოს რაც დარჩა გადასახდელი თანხა და კვლავ სთხოვოს მომხმარებელს კუპიურის
# მოთავსება, მანამ სანამ, გადასახდელი თანხა არ განულდება. ბოლოს კი დაუწეროს რამდენი ეკუთვნის ხურდა. ანუ ბოლო იტერაციაზე თუ დარჩენილია
# მაგალითად გადასახდელი თანხა 10 ლარ ი და მომხმარებელი შეიტანს 20 ლარიანს, დაუწეროს რომ ეკუთვნის 10 ლარი ხურდა.

#setting up variables
fee = 50
paid = 0
change = 0

#setting up booleon variable
is_on = True

#start of a while loop
while is_on:
    print(f"yur fee is {fee} GEL")
#trying the payment method
    try:
        payment = int(input("please insert 5 or 10 or 20 GEL"))

#checking for input and raising an error if inserted money is wrong
        if  payment!=5 and payment!=10 and payment!=20:
            raise ZeroDivisionError
#reminding user to only use 5 or 10or 20
    except ZeroDivisionError:
        print("please only insert 5 or 10 or 20 GEL")
#making sure that if user types in something that might cause valueerror it wontcrash the program
    except ValueError:
        print("please only insert 5 or 10 or 20 GEL")
#creating a block which scans our balance when there is no errors
    else:
        paid += payment
        fee -= payment
# setting up a condition to escape while loop, we give user change and thank him for using our services

        if fee <= 0:
            change = paid - 50
            print(f"thanks for using our terminal\n your change is {change}")
            #we escape while loop by converting the condition for while loop to false
            is_on = False







