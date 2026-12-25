def ChkPrime(no):
    bFlag = False
    for i in range(2,no,1):
        if(no%i == 0):
            return bFlag
    bFlag = True

    return bFlag
            


def main():
    iNo = int(input("Enter a Number : "))

    iNo = ChkPrime(iNo)
    if(iNo == True):
        print("Number is Prime ")
    else:
        print("Number is NOT prime")

if __name__ == "__main__":
    main()