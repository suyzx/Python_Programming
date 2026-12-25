def Sum(no1 , no2):
    Ans = no1+no2
    return Ans

def Sub(no1 , no2):
    Ans = no1-no2
    return Ans

def Mul(no1 , no2):
    Ans = no1*no2
    return Ans

def Div(no1 , no2):
    Ans = no1//no2
    return Ans
          

    
            


def main():
    No1 = int(input("Enter a Number : "))
    No2 = int(input("Enter a Number : "))
    iRet = 0

    iRet = Sum(No1, No2)
    print("Addition is : ",iRet)

    iRet = Sub(No1, No2)
    print("Subtraction is : ",iRet)

    iRet =  Mul(No1, No2)
    print("Multiplication is : ",iRet)

    iRet = Div(No1, No2)
    print("Division is : ",iRet)
    
if __name__ == "__main__":
    main()