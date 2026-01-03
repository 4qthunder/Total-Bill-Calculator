Height= float(input("Enter your height"))
bill =0
charge=0

if Height>120:
    age=int(input("Enter your age"))
    print("You can ride the roller coster")
    if age<=12:
        bill =5
        charge=5
        print("You have to pay extra charge i.e. $5")
    elif age<=18:
        bill =8
        charge=7
        print("YOu have to pay $7")
    else:
        bill = 10
        charge =9
        print("You have to pay $9")

    Photo= input("Do you want a photo for a few dollars ?")
    if Photo == "Yes" :
        bill = bill + charge

        print(f"The total bill is: ${bill} ")

else: 
    print("You must be of adequate height")