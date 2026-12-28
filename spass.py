import string
import secrets
import math
generate = int(input("1-generate password \n 2-create your own :"))
pool = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation
password=""
if generate == 1:
    for i in range (16):
        password+=secrets.choice(pool)
    print("password:",password)
    e=len(password)*math.log2(94)
    if e<40:
        print("weak password")
    elif e<60:
        print("moderate")
    elif e<80:
        print("strong")
    else:
        print("very strong")
else:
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
    l=[]
    for i,j in d.items():
        if j == 1:
            if i not in l:
                l.append(i)
    length=0
    for i in l:
        if i == 'l' or i == 'u':length+=26
        elif i == 'p' : length+=32
        elif i == 'd' : length+=10
    if d['s'] ==1 and length>0:
        e=len(password)*math.log2(length)
        if e<40:
            print("weak password")
        elif e<60:
            print("moderate")
        elif e<80:
            print("strong")
        else:
            print("very strong")
    else:
        print("password should be at least 10 chr long")