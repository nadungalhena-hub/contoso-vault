# num = ord("A")  #built in function Char ---> Number
# ch = chr(65)    #built in function Number ---> Char

# print(num)

# # output = print()
# # input = input()

# Num1 = input("num:") #Num1 = 3
# Num2 = input("num:") #Num2 = 1

# #print(Num1 + Num2)  # output is 31 because num1 & num 2 are strings 

# print(type(Num1))   #<class 'str'>

# print(int(Num1)+int(Num2))  # 4

# Num1: int = int(input()) # this is a type hint

# .isalpha() checks whether something is a letter.   ex: letter.isalpha()
# .isdigit() checks whether something is a digit (0–9).
# .isalnum() checks whether something is a letter OR a digit.

ALPHABEL_SIZE: int = 26

Word :str = input("Enter the word you want to encrypt: ")       # User enters the Word as a str
Key :int = int(input("Enter Key: "))                                # User enters the Key

#--------------- Encrypting The Word----------------------

chipertext = ""

for letter in Word:                              # Runs thru every letter in the Word
    
    if letter == " ":                            # Making the code to ignore the white spaces
        chipertext += " "
        continue

    if not(("A"<=letter<="Z") or ("a"<=letter<="z")):  # Ignoring Characters that are not letters
        chipertext+= letter
        continue

    shifted_letter = ord(letter)+Key             # Adding the Key to the ASCII Value of the letter


    if (ord(letter)>= ord("A") and ord(letter)<= ord("Z")):   # Checking for uppercase letters
        if(shifted_letter> ord("Z")):                         # If the letter> Z it again starts with A
            shifted_letter-= ALPHABEL_SIZE
        
    
    elif(ord(letter)>= ord("a") and ord(letter)<= ord("z")):  # Checking for lowercase letters     
        if(shifted_letter> ord("z")):                         # If the letter> z it again starts with a  
            shifted_letter-= ALPHABEL_SIZE
        

    
        
    chipertext+= chr(shifted_letter)                          # Adds the shifted letters to a Variable



     
print("chipertext:", chipertext)                              # prints the Encrypted Word
    

#--------------- Decrypting The Word----------------------

plain_text: str = ""

for letter in chipertext:                                    # Ignoring white spaces
    if (letter == " "):
        plain_text+= " "
        continue

    if not(("A"<=letter<="Z") or ("a"<=letter<="z")):       # If the character is not a letter continue 
        plain_text+= letter
        continue

    shifted_letter = ord(letter)-Key                        # Decrypting the letters 

    if ("A"<=letter<="Z"):                                  # checking for Uppercase 
        if(shifted_letter<ord("A")):
            shifted_letter+= ALPHABEL_SIZE

    elif("a"<=letter<="z"):                                 # checking for Lowercase
        if(shifted_letter<ord("a")):
            shifted_letter+= ALPHABEL_SIZE

    plain_text += chr(shifted_letter)                       # converting the shifted letter values to characters

print("Plain Text:", plain_text)                            # print the decrypted Word

assert plain_text == Word                                   # Assertion Check 