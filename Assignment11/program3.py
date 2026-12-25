def CountSum(no):
    Sum = 0
    Digit = 0

    if(no == 0):
        return 0
    
    if(no < 0):
        no = -no

    while(no != 0):        
        Digit = no % 10
        Sum = Sum + Digit
        no = no//10

    return Sum
            


def main():
    iNo = int(input("Enter a Number : "))

    iNo = CountSum(iNo)
    print("The Sum of Digits is : ",iNo)

if __name__ == "__main__":
    main()