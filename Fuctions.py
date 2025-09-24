# Functions:
# A function is a block of code that perform a specific task.
# It allows us to group instructions together and reuse them whenever we needed.
# Instaed of writing the same code again and again ,we just define a function once and call it whwnever required.
# Syntax:
# def function_name(parameters):
#     # function body code
#     return  #optional
# function_name()

# example:
# def greet ():
#     print("hello world")
#     # Calling a function :
#     def greet():#function name
#         print("hello world")
#         greet()#calling a function
# Passing parameters&Arguments:
name = "Nandhan"
print("Hello",name)        
def greet(name):
    print("hello",name)
greet("Anurag")
# Same task withoutfunction.
name="Nandhan"#here name is input variable (parameter,andd "nandhan"is value to the parameter(Argument))
print("hello",name)

# Type of Functions Arguments:
# A.Positional arguments
# When we pass Arguments in the same order as the function parameter , here they are called positional Arguments
# here the order (postion) is very important
def greet(rollno,name):
    print("Hello",name,"your roll no is ",rollno)
greet("L6","Nandhan")  

# B.Keyword arguments:
# When we pass values or arguments  by writing the parameter (variable-value),they are called as keyword Arguments.
def greet(rollno,name):
    print("Namaste",name,"anna nee roll no ",rollno)
greet(name="Manideep",rollno="F1")    
# Default Arguments:
# When a parameter has default value (assigning the value in parametr) in the function defination, it becomes a default argument
def greet(name="student"):
    print("Hello",name)
greet()
greet(name="Tony Stark")    

# D.Variable-Length Arguments:
# L=10,20,30,40,50
def sum1(*list1):
    sum2=0
    for i in range(len(list1)):
        sum2=sum2+list1[i]
    print(sum2)#150
    print(type(list1))
sum1(10,20,30,40,51,60,7)    
  
def details(**info):
    for i,j in info.items():
        print(i,"=",j)
details(Name="Tony Stark",Movie="Iron man",Production="Marvel Studios")

# Scope of the variable:

x=10#global variable
def var1():
    x=20#local variable
    print("inside var1 function",x)
var1()    
def var2():
    print("inside the var2function",x)
var2()

print("outside function",x)

# Lambda function:
# normal function:
def sqe(a):
    print(a*a)#25
sqe(5)    





