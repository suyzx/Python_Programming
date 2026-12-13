def Addition(No1,No2):
    Ans = No1 + No2
    return Ans

def Substraction(No1,No2):
    Ans = No1 - No2
    return Ans

def Multiplication(No1,No2):
    Ans = No1 * No2
    return Ans

def Division(No1,No2):
    Ans = No1 / No2
    return Ans

def main():
    print("Enter First Number: ")
    value1 = int(input())
    
    print("Enter Second Number : ")
    value2 = int(input())

    Sum = Addition(value1,value2)
    print("Addition is : ",Sum)
    
    Sum = Substraction(value1,value2)
    print("Substraction is : ",Sum)

    Sum = Multiplication(value1,value2)
    print("Multiplication is : ",Sum)

    Sum = Division(value1,value2)
    print("Division is : ",Sum)

if __name__ == "__main__":
    main()
