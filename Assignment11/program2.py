def ChkCount(no):
    iCount = 0
    Digit = 0

    if(no == 0):
        return 1
    
    if(no < 0):
        no = -no
        
    while(no != 0):        
        Digit = no % 10
        iCount = iCount+1
        no = no//10

    return iCount
            


def main():
    iNo = int(input("Enter a Number : "))

    iNo = ChkCount(iNo)
    print("The Count of Digits is : ",iNo)

if __name__ == "__main__":
    main()