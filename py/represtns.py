'''r represents an integer(positive integer) which contains no.of rats. and units is also a positive integer which means 
the  amount of food each rat consumes and array of size 'n' 
r=7
u=2
n=8
arr=[2,8,3,5,7,4,1,2]
conditions: return -1 if the array is null
return 0  if the total amount of food from all the houses is not sufficient for all the rats'''
r=int(input("enter how many rats")) 
u=int(input("enter unit"))
n=int(input("enter how many houses"))
arr=list(map(int,input().split()))[:n]
food=r*u
sum_food=0
c=0
if  n==0:
    value=-1
else:
    for i in arr:
        sum_food+=i
        c+=1
        if sum_food>=food:
            value=c
            break
        else:
            value=0
print(value)


