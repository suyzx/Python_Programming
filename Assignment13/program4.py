def BinEqi(no):
    Digit = 0
    rev = ""

    while(no != 0):
        Digit = no % 2
        rev = str(Digit)+rev
        no = int(no/2)

        

    return rev
    

    
            


def main():
    No1 = int(input("Enter a Number : "))
    
    Ans = BinEqi(No1)
    print(Ans)
    
    
    
if __name__ == "__main__":
    main()  