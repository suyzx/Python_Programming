Minimun = lambda no1,no2 : no1 if (no1<no2) else no2
     

def main():
    No1 = int(input("Enter an Number : "))    
    No2 = int(input("Enter an Number : "))

    Ans = Minimun(No1, No2)
    print("Minimun number is : ",Ans)

if __name__ == "__main__":
    main()  