def ChkGrater(no1,no2):
    if(no1>no2):
        print(no1,"is Grater")
    else:
        print(no2,"is Grater")

def main():

    No1 = int(input("Enter 1st Number"))
    No2 = int(input("Enter 2nd Number"))

    ChkGrater(No1,No2)

if __name__ == "__main__":
    main()