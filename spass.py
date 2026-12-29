#import all necessary modules
import string
import secrets
import math

#loop to create or generate password check if correct choice

while True:
    try:
        generate = int(input("1-generate password \n 2-create your own :"))
        if generate in (1,2):
            break
        else:
            print("enter 1 or 2")
    except ValueError:
        print("please enter a valid no.(1,2)")

#pool of available characters
pool = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation
password=""

#check entropy
def entropy(e):
    if e<40:
        print("password strength is(",round(e,2),"):weak password")
    elif e<60:
        print("password strength is(",round(e,2),"):moderate")
    elif e<80:
        print("password strength is(",round(e,2),"):strong")
    else:
        print("password strength is(",round(e,2),"):very strong")

#generate or create
if generate == 1:
    for i in range (16):
        password+=secrets.choice(pool)
    print("password:",password)
    e=len(password)*math.log2(94)
    entropy(e)

elif generate == 2:
    print("password should contain lowercase,uppercase,digits and punctuation")
    password = input("enter password:")
    d={'l':0,'u':0,'d':0,'p':0,'s':0}
    for i in password:
        if i not in pool :
            print("not supported")
        if i in string.ascii_lowercase:
            d['l']=1
        elif i in string.ascii_uppercase:
            d['u']=1
        elif i in string.digits:
            d['d']=1
        elif i in string.punctuation:
            d['p']=1
    if len(password)>=10:
        d['s']=1
    
    if 0 in d.values():
        print("add all necessary chr !!!")

    length=0
    #list of characters
    for i,j in d.items():
        if j == 1:
            if i == 'l' or i == 'u':length+=26
            elif i == 'p' : length+=32
            elif i == 'd' : length+=10
    #size check
    if d['s'] ==1:
        if length>0:
            e=len(password)*math.log2(length)
            entropy(e)
        else:
                print("password should not contain any blank spaces")
    else:
            print("password should be at least 10 chr long")
