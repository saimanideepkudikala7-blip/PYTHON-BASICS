# Tuple is a Collection data type, which is used to store the multiple values in a  single variable.
# Tuple is a ordered , immutable, also allows the duplicates values ,and can store mixed data types in values
# example:
coordinates= ("X","Y")
# My_tuple = (10,20,30)
# print(My_tuple)
# print(type(My_tuple))

# # Creating a tuple:
# # Empty tuple 
# Et = ()
# # tuple with numbers:
# N=(1,2,3,4,5,6)
# # Tuple with Strings:
# S=("a","b","c")
# # Tuple with mixed data types
# M=(24,3.14,"a","b",True)
# # Tuple with single element:
# a=10
# # Int
# b=[10] #list
# c=(10,)
# print(type(a))
# print(type(b))
# print(type(c))

# Accessing elements
# Tuple uses index values to access an element .
# A=(10,20,30,40)
# #i  0  1  2  3
# print(A[0])
# print(A[1])
# print(A[2])
# print(A[3])
# print(A[-1])
# print(A[-2])
# print(A[-3])

# Slicing the tuple :
# Extract part of the tuple using start index and end index \
# A=(10,20,30,40)
# print(A[1:3])
# print(A[:2])
# print(A[-1:-3])  
# In tuple, it will print before the end index value.

# Changing the values:
# A[1]=50
# print(A)
# # We can't change the value
# # TypeError: 'tuple' object does not support item assignment 
# # Tuples are immutable,So we can't change the values

# # append():
# A.append (50)
# print(A)
# TypeError: 'tuple' object does not support item assignment

# Length:
# A=(10,20,30,40)
# i=len(A)
# print(i)
# # Max:
# print(max(A))
# # Min:
# print(min(A))
# # Sum:
# print(sum(A))

# Concatenation:
# a=(1,2,3)
# b=(5,6,8,9)
# c=a+b
# print(c)

# # Searching and checking:
# a=(1,2,5,6,2,8,7,6,55,44)
# if 5 in a:
#     print("yes, it is there bro")
# else :
#     print("Sorry bro")
# # index():
# print(a.index(5)) 
# Iterating tuple using for loop:
# nested  Tuple:
# T=(10,(20,30),(40,50))
# print(T[1])
# print(T[1][0])
