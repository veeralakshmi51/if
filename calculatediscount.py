marketPrice=int(input("Enter the Market price for the product"))
if(marketPrice>10000):
    discount=int((20/100*marketPrice))
    print("You have ",discount," rupees discount")
    netAmount=marketPrice-discount
    print("The netamount with 20% discount: ",netAmount)
elif(marketPrice>7000 and marketPrice<=10000):
    discount=int((15/100*marketPrice))
    print("You have ",discount,"rupees discount")
    netAmount=marketPrice-discount
    print("The netamount with 15% discount: ",netAmount)
else:
    discount=int((10/100*marketPrice))
    print("You have ",discount," rupees discount")
    netAmount=marketPrice-discount
    print("The netamount with 10% discount: ",netAmount)


