def ChkPerfect(no):

    sum = 0

    for i in range(1,no,1):
        if(i % 2 == 0):
            sum = sum + i

    if(no == sum):
        return True
    else:
        return False

    
            


def main():
    No1 = int(input("Enter a Number : "))
    
    iRet = ChkPerfect(No1)
    if(iRet == True):
        print("Number is Perfect")
    else:
        print("Number is NOT Perfect")
    
    
if __name__ == "__main__":
    main()  