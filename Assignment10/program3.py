def Fact(no1):
    iFact = 1
    for i in range(1,no1+1,1):
        iFact = iFact * i
    
    return iFact

def main():

    No1 = int(input("Enter a Number : "))

    iRet = Fact(No1)
    print("Factorial is ",iRet)

if __name__ == "__main__":
    main()