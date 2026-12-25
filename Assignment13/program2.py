def Area(radius):

    Ans = 3.14 * radius *radius
    return Ans
          

    
            


def main():
    No1 = int(input("Enter a Radius : "))
    
    iRet = Area(No1)
    print("Area of a Circle is : ",iRet)

    
    
if __name__ == "__main__":
    main()  