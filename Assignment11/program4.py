def ReverseNum(no):
    Digit = 0

    if(no == 0):
        return 0
    
    if(no < 0):
        no = -no

    while(no != 0):        
        Digit = no % 10
        print(Digit)
        no = no//10

    
            


def main():
    iNo = int(input("Enter a Number : "))
    ReverseNum(iNo)
    
if __name__ == "__main__":
    main()