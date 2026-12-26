n=int(input())
a=1
b=1
if n==0:
    print(0)
if n==1:
    print(1)
for i in range(2,n+1):
    print(a)
    c=a+b
    a=b
    b=c