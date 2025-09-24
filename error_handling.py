# Error Handling:
# =>Errors are mistakes in a program that stop it from working correctly.
# =>Exception is a special type of errror that occurs while the program is running
# => Python provides ways to handle exceptions so that the program doesn't crash suddenly

# Types of error :
# 1.Compile-time Error:(Syntax Error)
# Errors that happen when the code is not written correctly(wrong syntax)
# 2.Runtime Error:(Exceptions)
# Errors happens when the program is running.
# 3.Logical Error:
# Errors when the program runs but gives wrong output because the logic is wrong.

# Types of exception in python :
# 1. Zero Division ERrror
# 2. Value Error
# 3. Index Error
# 4. Key Error
# 5. Type Error
# 6. File not found error
# 7. Name Error

# 1. Zero Division Error:
# It is an exeception which divides a number by zero.
# try:
#     a = int(input("Enter the numerator:"))
#     b = int(input("Enter the denominator:"))
#     c=a%b
#     print(c)
# except ZeroDivisionError:
#     print("The values given is invalid because denominator should not be zero")

# try:
#     i=3
#     n = int (input("Enter the n value")) 
#     if i%n==0:
#         print("Yes,number is multiple of",n) 
#     else:
#         print("No,number not is multiple of",n) 

# except ZeroDivisionError:
#     print("Error: Division by zero is not possible")             

# Value Error  :
# It's an exception that gives as invalid value given.
# try:
#     rollno = int(input("Enter your roll no:"))
# except ValueError:
#     print("Error: Given value is not in the integer datatype")    
    
# Index Error:
# try:
#     list = [10,20,30,40,50,60]
#     n = int (input("Enter the input value:"))
#     print(list[n])
# # except:
#     print("Error: the given index is not from the list")

# # Key Error:
# try:
#     Dict = {"name":"nandhan","Roll no":"L6"}
#     print(Dict["age"])
# except KeyError:
#     print("Error:the given key is not from the list")        

# Type Error:
# try:
#     list =[10,20,30]
#     Sum=list + 5
#     print(Sum)
# except TypeError:
#     print("INvalid type operation.") 

# Name errror:
# try:
#     print(Mult)
# except NameError:
#     print("Variable not declared")    

# File not found errror:
try:
    file = open("detail.txt","r")
    print(file.read())
except:
    print("File is not found in the system")
finally:
    print("Program is excuted")



