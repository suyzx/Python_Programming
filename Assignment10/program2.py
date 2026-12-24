def Sum(no1):
    sum = 0
    for i in range(1,no1+1,1):
        sum = sum + i
    
    return sum

def main():

    No1 = int(input("Enter a Number : "))

    iRet = Sum(No1)
    print("Sum is ",iRet)

if __name__ == "__main__":
    main()