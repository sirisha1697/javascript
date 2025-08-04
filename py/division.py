s = int(input("enter  range"))
c=0
for i in range(s):
    n = int(input())
    if n % 3 == 0 and n % 5 == 0:
        c += 1
print(c)
