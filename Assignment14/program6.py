ODD = lambda no1 : True if (no1 % 2 == 1) else False
     

def main():
    No1 = int(input("Enter an Number : "))    

    Ans = ODD(No1)
    print("number is  ODD ? : ",Ans)

if __name__ == "__main__":
    main()  
