'''Identity operators are used to compare the values in a given sequence and return the boolean values'''
x=[1,2,3]
y=[4,5,6]
z=x
print(x is z)
print(x is y)
print(z is y)
print(y is not z)
print(x is not y)
print(z is not y)