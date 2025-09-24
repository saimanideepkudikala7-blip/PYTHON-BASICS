# Sets:
# Set is a collection data type which is used to stored multiple values in a single variable.
# Sets are unorderd ,unindexed,mutable,and they do not allow duplicate values.
# They are useful when you want to store unique elements and perform the mathematical operations 
# like union , intersection and difference.
# Syntax :
# My_set = {element1,element2,element3}
# Characteristics of sets :
# Unordered :
# Example: {1,2,3}and {3,2,1} are considered the same set. 
# Unindexed:
# You cannot access set elements set elements by the elements
# by the index like lists or tuples . set[1]
# a={1,2,3}
# print(a[1])
# Unique values only: Duplicate values are automatically removed from the set 
# a={1,2,1,3,3,1,2,2,3,1,3,1,2}
# print(a)
 
# Creating a set :
# s1={1,2,3}
# s2={10,12.3,"hello",True}

# Empty set:
# S={}
# print(type(S))
# S1=set()
# print(type(S1))

# Accessing sets:
# We cannot directly access an element using index but we access an element using loops. 
# A={"rajinikanth","Nagarjuna","upendra"}
# for role in A:
#     print(role)
# Adding  an element in sets:
# S={12,18,20}
# S.add(25)#adds only single element in any position 
# S.update([34,29])#adds the multiple values in the set 
# print(S)
# # Deleting the elements in set:
# S.remove(25)
# print(S)
# discard(): removes the element , but it gives no error if the value is not found in the set
# S={12,180,20,25,34,29,25}
# S.discard(26)
# print(S)
# # pop():Removes the random element from the set.
# S={12,18,20,25,34,29,25}
# S.pop()
# print(S)

# Clear(): Removes the every element from tyhe set.
# S={12,18,20,25,34,29,25}
# S.clear()
# print(S)
# Mathematical operations in set:
# Union"U"="|"
# A={1,2,3}
# B={4,5,6}
# print(A|B)
# Intersection = &:
# A={1,2,3,4}
# B={3,4,5,6}
# print(A&B)
# # Difference "-"= "-":
# A={1,2,3,4}
# B={3,4,5,6}
# print(A - B)
# print(B-A)

# Symmetric difference=" ^ ":
# A={1,2,3,4}
# B={3,4,5,6}
# print(A^B)

#  Mathematical operations usding functions:
# A={1,2,3,4}
# B={3,4,5,6}
# # Union 
# print(A.union(B))
# # Intersection
# print(A.intersection(B))
# # Difference
# print(A.difference(B))
# # Symmmetric difference:
# print(A.symmetric_difference(B))

# # len():
# S={1,2,3,4,5,6}
# print(len(S))

# # max():
# S={10,15,82,66,22}
# print(max(S))

# # min():
# S={10,15,82,66,22}
# print(min(S))

# # sum()
# S={10,15,82,66,22}
# print(sum(S))
# S.sort()
# print(S)