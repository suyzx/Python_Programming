def Area(no1, no2):

    Ans = no1*no2
    return Ans
          

    
            


def main():
    No1 = int(input("Enter a Length : "))
    No2 = int(input("Enter a Width : "))

    iRet = Area(No1 , No2)
    print("Area of a Rectangle is : ",iRet)

    
    
if __name__ == "__main__":
    main()  