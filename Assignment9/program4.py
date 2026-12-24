def ChkCube(no1):
    Ans = no1 * no1* no1
    return Ans
    

def main():

    No1 = int(input("Enter a Number : "))

    iRet = ChkCube(No1)
    print("The Cube of",No1,"is -> ",iRet)

if __name__ == "__main__":
    main()