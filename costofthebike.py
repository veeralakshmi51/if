tax=None
cost=int(input("Enter cost of the bike"))
if(cost>100000):
    tax=cost*0.15
elif(cost>50000 and cost<=100000):
    tax=cost*0.1
else:
    tax=cost*0.05
print("The road tax is",tax)
