km=int(input())
type=input()
if type=="P":
    bill=30*km
    total=(bill*10/100)+bill
    print(total)
elif type=="L":
    bill=20*km
    total=(bill*10/100)+bill
    print(total)
elif type=="O":
    bill=15*km
    total=(bill*10/100)+bill
    print(total)