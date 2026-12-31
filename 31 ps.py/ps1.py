n = int(input())
a = 0
b = 1
s = ""
for i in range(n):
    s = str(a) + " " + s
    c = a + b
    a = b
    b = c

print(s)