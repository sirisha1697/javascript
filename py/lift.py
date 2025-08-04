c=int(input("enter capacity"))
m=int(input("enter no.of members"))
rounds=m//c
if m%c!=0:
    rounds += 1
    print(rounds)
else:
    print(rounds)

