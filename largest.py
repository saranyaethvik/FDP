a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))

if a > b and a > c:
    print("A is biggest")
elif b > c:
    print("B is biggest")
else:
    print("C is biggest")