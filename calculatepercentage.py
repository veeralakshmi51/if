a=int(input("Plase enter how many days you are present"))
totalWorkingDays=250
absent=totalWorkingDays-a;
print("Absent Days:",absent)
presentPercentage=int((a/totalWorkingDays)*100)
print("Total Percentage",presentPercentage)
if(presentPercentage<75):
    print("You are not allowed to write your exam")
else:
    print("You are allow to write your exam")
