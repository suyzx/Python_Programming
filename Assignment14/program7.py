Display = lambda no1 : True if (no1 % 5 == 0) else False
     

def main():
    No1 = int(input("Enter an Number : "))    

    Ans = Display(No1)
    print("Is Number Divisible by 5 : ",Ans)

if __name__ == "__main__":
    main()  
