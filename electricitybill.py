unit=int(input("Enter unit"))
if(unit<100):
         print("No charge")
elif(unit>=100 and unit<200):
    print("""The total unit bill is """,unit*5)
elif (unit>=200):
    print("""The total unit bill is """,unit*10)
