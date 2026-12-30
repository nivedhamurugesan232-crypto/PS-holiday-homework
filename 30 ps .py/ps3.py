n=int(input())
if n<=100:
    total=n*8
    print(total)
elif n>100 and n<=300:
    total=100*8+(n-100)*12
    print(total)
elif n>300:
    total=100*8+200*12+(n-300)*15
    print(total)