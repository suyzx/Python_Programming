def ChkDiv(no1):
    if((no1 % 3) == 0 and (no1 % 5)==0):
        print("Number is Divisible by both 3 and 5 ")
    else:
        print("Not Divisible ")

def main():

    No1 = int(input("Enter a Number : "))

    ChkDiv(No1)
   

if __name__ == "__main__":
    main()