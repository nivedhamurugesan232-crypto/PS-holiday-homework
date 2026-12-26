n=int(input())
m=0
p=1
u=n
i=1
total=0
a=n//10
b=n%10
m=a+b
j=a*b
total=m+j
print(total)
if total==u:
    print("Great")
else:
    print("no")
