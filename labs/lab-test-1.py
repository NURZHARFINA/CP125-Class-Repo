# Programmer's name : Zharfina
#  Problem description : This program are create for lets a user log in to an ATM using a PIN , if the user fail for 3 attempts the account will be locked

def login(correct_pin):
    attempts = 0

    while attempts < 3 :
        pin = input("Enter PIN: ")

        if pin == correct_pin :
            print("Access granted")
            return

        else:
            print("Wrong PIN")
            attempts += 1 

    print("Account locked")

# main program 
login("1234")