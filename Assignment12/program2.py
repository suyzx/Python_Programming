def Fact(no):
    
    for i in range(1,no+1,1):
        if(i%2 == 0):
            print(i)       

    
            


def main():
    iNo = int(input("Enter a Number : "))
    Fact(iNo)
    
if __name__ == "__main__":
    main()