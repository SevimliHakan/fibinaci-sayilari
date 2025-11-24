a=(0)
b=(1)
s=(1)
devam=True
c=input("kacici sayiya kadar bilmek istersiniz ")
print("")
print("")
c=int (c)
while devam :
        a=a+b
        a2=str (a)
        s2=str(s)
        print(s2+"."+" "+a2)
        c=c-1
        if c==0 :
            exit()
        s=s+1
        b=a+b
        s2=str(s)
        b2=str (b)
        print(s2+"."+" "+b2)
        c=c-1
        if c==0 :
            exit()
        s=s+1
        