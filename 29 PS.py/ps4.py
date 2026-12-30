months=int(input())
if months==12 or months==1 or months==2:
    print("cold season")
elif months==3 or months<=5:
    print("Summer")
elif months==6 or months<=9:
    print("Monsoon")
elif months==10 or months==11:
    print("Winter")
elif months>12:
    print("invalid month")