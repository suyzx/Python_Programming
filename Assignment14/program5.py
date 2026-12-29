Even = lambda no1 : True if (no1 % 2 == 0) else False
     

def main():
    No1 = int(input("Enter an Number : "))    

    Ans = Even(No1)
    print("number is  even ? : ",Ans)

if __name__ == "__main__":
    main()  
