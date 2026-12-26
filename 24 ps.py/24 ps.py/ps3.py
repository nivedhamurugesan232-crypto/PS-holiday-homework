InitialValue=int(input())
dailyIncrease=int(input())
days=int(input())
total=InitialValue
for i in range(1,days):
    InitialValue=InitialValue+dailyIncrease
    total=total+InitialValue
print(total)

    