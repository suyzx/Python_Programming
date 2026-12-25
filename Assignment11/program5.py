def CountPalindrome(no):
    
    Digit = 0
    temp = no
    newn = 0
    
    if(no == 0):
        return 0
    
    if(no < 0):
        no = -no

    while(no != 0):        
        Digit = no % 10
        newn = (newn *10)+Digit
        no = no//10

    if(temp == newn):
        return True  
    else:
        return False

def main():
    iNo = int(input("Enter a Number : "))

    iNo = CountPalindrome(iNo)
    if(iNo == True):
        print("Number is Palindrome")
    else:
        print("Number is NOT Palindrome")

if __name__ == "__main__":
    main()