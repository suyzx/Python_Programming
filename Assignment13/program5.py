def Display(no):
    if(no >= 75):
        print("Distinction")
    elif(no>=60):
        print("First Class")
    elif(no>=50):
        print("Second Class")
    elif(no<50):
        print("FAIL")
    
def main():
    No1 = int(input("Enter a Number : "))
    
    Display(No1)
    
    
    
if __name__ == "__main__":
    main()  