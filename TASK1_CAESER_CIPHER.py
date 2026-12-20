print("Welcome to our application")
print("Here we can encrypt and decrypt text that is provided as input by you !")
print("MENU")
print("--------------------")
print("select the following options regarding your choice :")
print("1. Encryption")
print("2. Decryption")
print("3. Exit")
choice_value = int(input("enter your choice :"))

def encryption () :
    print("To get started enter a text !")
    plain_text =input("Enter the text to be encrypted :").upper()
    shift_value =int(input("Enter the value to be considered while shifting :"))

    encrypted_text = ""
    for letter in plain_text:

        if letter.isalpha():
            numeric_value = ord(letter) - 65

            shifted_value = (numeric_value + shift_value) % 26

            encrypted_letter = chr(shifted_value + 65)

            encrypted_text += encrypted_letter

        else:
            encrypted_text += letter

    print("Encrypted message:", encrypted_text)
pass 

def decryption() :
    print("To get started enter a text !")
    encrypted_text =input("Enter the text that is already encrypted :").upper()
    shift_value =int(input("Enter the value to be considered while shifting :"))
    decrypted_text = ""
    for letter in encrypted_text:

        if letter.isalpha():

            numeric_value = ord(letter) - 65

            shifted_value = (numeric_value - shift_value) % 26

            decrypted_letter = chr(shifted_value + 65)

            decrypted_text += decrypted_letter

        else:
            decrypted_text += letter

    print("Decrypted message:", decrypted_text)
pass 

if choice_value == 1 :
    print("Encryption has been choosen")
    encryption ()
elif choice_value == 2 :
    print ("Decryption has been choosen")
    decryption()
elif choice_value == 3 :
    print("Exiting the application")
    raise SystemExit
else :
    print("Incorrect choice")
    raise SystemExit
