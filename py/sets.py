#set is a collection unordered/ordered colllection of data elememts
"""
A set can be enclosed within {} seperated by (,)
syntax
setname = {value1,value2,.....valuen}
"""
myset1={1,2,3,4,66.89,45+78j,"string",(3,45,56)}
#myset1 is a setname
#{1,2,3,4,66.89,45+78j,"string",[1,2,3],(3,45,56)}#items/values/elemets
print(myset1)
print(type(myset1))
"""
Note : In a set a list cant be accepted
"""

#Dictionary is a collection  of key value Pairs
"""
A dictionary can be represented using the {} seperated by(,)
syntax
dictionary name = {key1:value1, key2:value2, key3:value3}
"""
mydictionary={"name":"gwt", "age":23, "place":"AP"}
print(mydictionary)
print(type(mydictionary))
#Inorder to print the individual values we are using keys
print(mydictionary["name"])
print(mydictionary["age"])