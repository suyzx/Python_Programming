def Even(no1):
    
    for i in range(1,no1+1,1):
        if((i % 2) ==0):
            print(i)

    
   

def main():

    No1 = int(input("Enter a Number : "))

    Even(No1)

if __name__ == "__main__":
    main()