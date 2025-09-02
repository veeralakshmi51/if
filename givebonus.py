salary=int(input("Enter your salary"))
exp=int(input("How many years of experience do you have"))
if(exp>10):
    bonus=(10/100*salary)
    #bonus=salary/10
    print(bonus)
elif(exp>=6 and exp<=10):
    bonus=salary/8
    print(bonus)
else:
    bonus=salary/5
    print(bonus)
