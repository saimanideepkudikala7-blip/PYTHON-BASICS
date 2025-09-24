# Arrays in python :-
# An     array is collection of elements of the same dattype  stored in a continuous memory location.
# Array are used to store multiple values in a single variable

# Why Arrays?
# Easy to manage multiple values
# Allows faster operations like searchingand sorting
# Using in matheamtical and scientific problems
# Save memory

# Importing the array module 
import array as arr

# Creating an arrray:
Numbers = arr.array('i',[1,2,3,4,5])
print(type(Numbers))
print(Numbers)
# i=integer
# f=float
# u=string
# Accessing array elements:
print(Numbers[0])#1
print(Numbers[3])
print(Numbers[-1])

# Adding an element in array:-
# apppend:"
Numbers.append(7)
print(Numbers)
# Insert():
Numbers.insert(2,6)
print(Numbers)
# Extend():
Numbers.extend([8,9])
print(Numbers)
# Deleting an element:
# Remove():
Numbers.remove(2)
print(Numbers)
# Updating an element:
Numbers[0]=10
print(Numbers)

# Looping through Arrays:
for i in Numbers:
    print(i)

    
