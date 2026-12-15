#Programmer's Name : Anis Soleha Binti Salidin@Sallehuddin
#Problem Description : Write a Python program that lets a user log in to an ATM using a PIN

def login (correct_pin):
    for i in range(3):
        pin = int(input("Enter PIN: "))
        if pin == correct_pin:
            print ("Access granted")
            return None
        else:
            print ("Wrong PIN")
    print ("Account locked")

correct_pin = 1234
login = login(correct_pin)