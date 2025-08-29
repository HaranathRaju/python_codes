a=36
rev=str(a)[::-1]
rev=int(rev)
total=str(a+rev)
flag=True
for i in range(len(total)):
    b=int(total[i])
    if b%2!=0:
        pass
    else:
        flag=False  

if flag:
    print("True")
else:
    print("False")       
    


