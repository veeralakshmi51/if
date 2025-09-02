percentValue=int(input("Enter a percentage value between 1 to 100: "))
if(percentValue<25):
    print("The grade is D")
elif(percentValue>=25 and percentValue<45):
    print("The grade is C")
elif(percentValue>=45 and percentValue<50):
    print("The grade is B")
elif(percentValue>=50 and percentValue<60):
    print("The grade is B+")
elif(percentValue>=60 and percentValue<80):
    print("The grade is A")
else:
    print("The grade is A+")
