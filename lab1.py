total_amount=int(input("total purchase amount: "))
if total_amount<1000:
    print("total_amount")
elif 1000<=total_amount<5000:
    print(total_amount-(total_amount*0.10))
elif 5000<=total_amount<10000:
    print(total_amount-(total_amount*0.20))
else:
    print(total_amount-(total_amount*0.25)-500)