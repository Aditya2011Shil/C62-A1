def CheckifSame(number1,number2):
    if((number1^number2)!=0):
        print("Numbers are not same.")
    else:
        print("Numbers are same")
number1=int(input("Enter the 1st number: "))
number2=int(input("Enter the 2nd number: "))
CheckifSame(number1,number2)