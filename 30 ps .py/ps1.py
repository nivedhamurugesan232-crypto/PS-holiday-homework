n=int(input())
a=0
b=1
k=int(input())
for i in range(0,n+1):
    if i>k:
        print(a)
    c=a+b
    a=b
    b=c    