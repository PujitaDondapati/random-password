import string
import random

l = int(input("Enter password length: "))

print('''Choose requirements for password from these : 
         1. Letters
         2. Digits
         3. Special characters
         4. Exit''')
pswd = ""
while(True):
    i = int(input("Pick choice to incuded in your pswd "))
    if(i == 1):
        pswd += string.ascii_letters
    elif(i == 2):
        pswd += string.digits
    elif(i == 3):
        pswd += string.punctuation
    elif(i == 4):
        break
    else:
        print("Please pick a valid option!")
pswdlist = []
for i in range(l):
    p = random.choice(pswd)
    pswdlist.append(p)
print("The random password is " + "".join(pswdlist))
