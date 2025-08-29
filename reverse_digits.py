s="a1b2c3d4"
l=""
d=""
for i in range(len(s)):
    if "a"<=s[i]<="z":
        l+=s[i]
    else:
        d+=s[i]
d=d[::-1]
a=""
for i in range(len(l)):
    a+=l[i]+d[i]
print(a)    

              

    
