percentage=int(input("Enter percentage value between 1 to 100: "))
if(percentage<40):
    print("Failed")
elif(percentage>=40 and percentage<55):
    print("Fair")
elif(percentage>=55 and percentage<65):
    print("Good")
else:
    print("Excellent")
