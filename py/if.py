'''write a program to accept 2 numbers and mathematical operators and perform operation accordingly
enter the number:7
enter second number:8
enter operator:+
your answer is 15
'''
s=int(input("enter 1st number"))
n=int(input("enter 2nd number"))
operator=input("enter a operator")
if operator=="+":
    print(s+n)
elif operator=="-":
    print(s-n)
elif operator=="/":
    print(s/n)
elif operator=="%":
    print(s%n)
elif operator=="*":
    print(s*n)