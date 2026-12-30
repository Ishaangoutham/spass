#import all necessary modules
import string
import secrets
import math
import re

#loop to create or generate password check if correct choice
while True:
    try:
        print("1 - generate password\n2 - create your own")
        generate = int(input("enter your choice [1/2]:"))
        if generate in (1,2):
            break
        else:
            print("enter 1 or 2")
    except ValueError:
        print("please enter a valid no.(1,2)")
    except KeyboardInterrupt:
        print("\nexiting....")
        exit()


#pool of available characters

su=string.ascii_uppercase
sl=string.ascii_lowercase
sd=string.digits 
sp=string.punctuation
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


c_lines=set()
#file containing 100k most common passwords
try:
    with open ("100k-most-used-passwords-NCSC.txt","r",encoding="utf-8") as f:
        for i in f:
            c_lines.add(i.strip().lower())
except FileNotFoundError:
    print("the common password file is not found")

#check if common
def check(password):
    if password.lower() in c_lines:
        return True
    
#check if repeated chr occur 
def warn(password):
    match = re.search(r"(.)\1{2,}",password)
    if match:
        print("warning ! : the password has repeated pattern of :",match.group())
        return True

#check sequence
def sequence(password):
    k=4
    l=[sl,sd,"qwertyuiop","asdfghjkl","zxcvbnm"]
    for i in range(len(password)-k+1):
        c=password[i:k+i]
        for j in l:
            if c.lower() in j or c.lower() in j[::-1]:
                print("warning ! : the password has common sequence of :",c)
                return True    
try:
    #generate or create
    if generate == 1:
        p=[su,sl,sd,sp]
        chrs=[]
        for i in range (len(p)):
            j=secrets.choice(p)
            chrs.append(secrets.choice(j))
            p.remove(j)
        for i in range (12):
            chrs.append(secrets.choice(su+sl+sd+sp))
        secrets.SystemRandom().shuffle(chrs)
        password="".join(chrs)
        print("password:",password)
        e=len(password)*math.log2(94)
        entropy(e)

    elif generate == 2:
        print("password should contain \n lowercase,uppercase,digits and punctuation")
        password = input("enter password:")
        d={'l':0,'u':0,'d':0,'p':0,'s':0}
        for i in password:
            if i not in sl+sp+su+sd :
                print("not supported")
            if i in sl:
                d['l']=1
            elif i in su:
                d['u']=1
            elif i in sd:
                d['d']=1
            elif i in sp:
                d['p']=1
        if len(password)>=10:
            d['s']=1
        if d['s']!=1:
            print("it should be at least 10 chr long")
        elif 0 in d.values() :
            print("add all necessary chr !!!")
        
        elif check(password):
            print("its a common password")
        else:
            is_warn=warn(password)
            is_sequence=sequence(password)
            if is_warn and is_sequence:
                e=len(password)*math.log2(94)-15
                entropy(e)
            elif is_warn:
                e=len(password)*math.log2(94)-7
                entropy(e)
            elif is_sequence:
                e=len(password)*math.log2(94)-7
                entropy(e)
            else:
                e=len(password)*math.log2(94)
                entropy(e)
except Exception as e:
    print(e,"occurred")
except KeyboardInterrupt:
        print("\nexiting....")
        exit()