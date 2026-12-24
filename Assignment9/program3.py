def ChkSquare(no1):
    Ans = no1 * no1
    return Ans
    

def main():

    No1 = int(input("Enter a Number"))

    iRet = ChkSquare(No1)
    print("The Square of",No1,"is -> ",iRet)

if __name__ == "__main__":
    main()