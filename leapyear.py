year=int(input("Enter Year: "))
if(year%4==0 and year%100!=0):
    print("Leap year")
    print("*****")
elif(year%400==0):
    print("Leap Year")
    print("@@@@@@")
else:
    print("Not a leap year")
    
