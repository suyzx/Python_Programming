def ChkVowel(Ch):
    Digit = 0

    if(Ch == 'a' or Ch == 'e' or Ch == 'i' or Ch == 'o' or Ch == 'u' or
        Ch == 'A' or Ch == 'E' or Ch == 'I' or Ch == 'O' or Ch == 'U' ):
        print("Vowel")
    else:
        print("Consonant")

    
            


def main():
    ch = str(input("Enter a Character : "))
    ChkVowel(ch)
    
if __name__ == "__main__":
    main()