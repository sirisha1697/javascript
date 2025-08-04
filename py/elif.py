'''write a program to accept percentage from the user and display the following according to the criteria given
    percentage             category
          <40                failed
          >40 and <=55       fair
          >=50 and <=65      good
          >=65               excellent
'''
n=int(input("enter percentage"))
if n<40:
    print("failed")
elif n>40 and n<=55:
    print("fair")
elif n>55 and n<=65:
    print("good")
elif n>65 :
    print("excellent")
else:
    print("no percentage")