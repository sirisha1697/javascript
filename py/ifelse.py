'''accept the no.of days from the users and calculate the charge for library according to following
till five days:the 4/days
atleast 15 days :the 5/day '''

day=int(input("enter no.of days"))
if day <=5 :
    print(day*2)
elif day>=6 and day<=10:
    print(day*3)
elif day>=11 and day<=15:
    print(day*4)

