# # Collection  data types 
# a=[10,20,30,40,50]#integer values 
# print( 10 in a)
# print(a)
# fruits = ["apple","banana","mango"]#Strings values
# list2=[10.1,20.2,30.3,40.4,50.5]#float values
# list3=[True,False,True,True]#Boolean values
# list4=[10,20.5,"hello",True,"False"]#Multi datatypes values
# # Output 
# print(type(list4))
# print(list4)
# # Index
# print(list4[3])
# print(list3[2])
# print(fruits[2])
# # By negative values 
# print(list2[-1]) 
# print(list4[-4])
# # Slicing 
# print(list3[1:3])
# print(list4[1:3])
# slc1=["prabhas","ballaya","PSPK","bob","Bhaai"]
# print(slc1[1:3])
# print(slc1[1:4])
# print(slc1[:4])
# print(slc1[-3:0])
# print(slc1[:5])
# slc2=["BMW","BENTLEY","BUGGATI","BENZ"]
# print(slc2[2:3])
# print(slc2[0])
# print(slc2[:5])
# print(slc2[-4])

# Adding elements in list 
# 1. Append 
# kalkicast=["prabhas","kamal h","amitab b","deepika p","ssr"]
# print(kalkicast)
# kalkicast.append("disha patani")
# print(kalkicast)
# # 2. Insert
# kalkicast.insert(2,"Vijay D")
# print(kalkicast)
# # 3. Extending
# kalkicast.extend(["RGV","bujji","Vijay D"])
# print(kalkicast)
# kalkicast.insert(4,"Bramhi")
# print(kalkicast)
 
# #  Removing Elements inn the list 
# # remove():
# kalkicast.remove("Vijay D")
# print(kalkicast)
# # pop:
# kalkicast.pop(6)
# print(kalkicast)
# # clear:
# kalkicast.clear()
# print(kalkicast)

# Changing the Elements :
# kalkicast[1]="Sandeep R V" 
# print(kalkicast)

# Mathematical Operations in lists 
# Concatenation:
# a=[1,2]
# b=[3,4]
# c=a+b
# print(c)
# # Repetition :
# a=["hi"]
# n=int(input("Enter the n value:"))
# b=a*n
# print(b)
# Searching and Checking:
a=[2,4,6,8,8,8,10,12,16,14]
# if 2 in a:
# #     print("yes.item is present in the list")

# #     print( 3 not in a)
# #     # Index ():
# # print(a.index(8))
# # # Count():
# cnt =0
# print(a.count(8))
# for i in range(10):
#     if i==8:
#         cnt= cnt+1
#         print(cnt)

# #  sorting():sort()
# st=[25,12,5,31,13,18,7,45,8,55,68]
# # st.reverse()
# st.sort()
# print(st)
# # reversing():reverse()
# st.reverse()
# print(st)       
# st1 = [25,8,4,7,10]
# st1.sort(reverse=True)
# print(st1)

# Copying the list:
# frd1 = ['a','b','c','d',]
# frd2=frd1.copy()
# print(frd2)
# frd2[2]='B'

# Cities = ['Hyderabad','Chennai','Kolakata','Mumbai','Bengaluru']
# city=Cities.copy()
# print(city)
# city[3]='Vizag'
# print(city)
# Built in Functions with loops:
# Python Programming provides many ready-made funstions to work with the list
# len():Returns the number of elements 
# st=[25,12,5,31,13,18,7,45,8,55,68] 
# print(len(st))
# # max:Returns the maximunm element from the list 
# print (max(st))
# # min():Returns the minimum element from the list
# print(min(st))
# # sum():Returns the total sum of all numeric elements 
# print(sum(st))
# Multiple values using input data to the list 
# a="hello world to the pytthon programming "
# b=a.split()
# print  (b)
# a=(map(int, input("Enter the multiple values :").split()))
# print (a)
# b=input("enter the multiple values :").split()
# print(b)

# Traversing a list:
# Accessing the elements using a loop:
# cars=['thar','jaguar','audi','bmw']
# for car in cars:
#     print("cars=",car)
#     # Using index with for loop 
#     a=len(cars)
#     for i in range(0,a):
#         print("cars",i,cars[i])
# Adding elements using for loop:

# list1=[]
# n=int(input("enter the number of list values:"))
# for i in range(0,n):
#     a = input("Enter the list values:")
#     list1.append(a)
# print(list1)   
# # Give the input values to the lists from 0 to 10 
# list1=[]
# n=int(input("Enter the number of list values:"))
# for i in range(n):
#     list1.append(i)
# print(list1)    

    # Sum of list items=10 20 30 40 50 without using sum()
# list=[10,20,30,40,50]
# sum = 0
# for i in list:
#     sum = sum+i
# print(sum)    
                                       
# Convert ["p","y","t","o","n"] to python 
# list=["y","t","o","n"]
# word = "p"
# for i in list:
#     word = word+i
# print(word)

# Find the maximum and minimum number from list without using max() and min()
# list1=[2,5,9,3,7,5,1,4,]
# list1.sort()
# print(list1)
# print("Maximum of list:", list1[7])
# print("Minimum of list:", list1[0])

    # another method 
# list1=[52,7,18,12,31,45,17,10,23,229,227]
# max1 = list1[0]# 229
# min1 = list1[0]#7
# for num in list1: #52,7,18,12,31,45,17,10,23,229,227
#     if num > max1:
#         max1 = num
#     if num < min1:
#         min1 = num

# print(max1)
# print(min1)            

# Searching for an element in a list
# names=["modi","kcr","pspk"]
# searching_name=input("enter the name:")
# found=False
# for i in names:
#     if searching_name ==i
#     found=True
# if found :
#     print("yes")
# else:
#     print("no")         
# count even and odd numbers 
# numbers=[7,10,12,17,18,23,31,45,227,229]
# # o=7
# # e=3
# evn_cnt = 0
# odd_cnt = 0
# for i in range (len(numbers)): 
#     if numbers[i]%2==0:
#         evn_cnt += 1
#     else:
#         odd_cnt += 1
# print("Numbers of even numbers are:",evn_cnt)
# print("Number of odd numbers are:",odd_cnt)  
# Rversing a list without reverse 
# a=[10,20,30,40,50,60]
# l=len(a)
# r_list=[]
# for i in range(l-1,-1,-1):
#     r_list.append(a[i])
#     print(r_list)

# Removing all negative numbers using loop
# e=[-56,-9,2,-8,-30,30,45,23,-19,72,-55,-18,7]
# l=len(e)
# positive_list = []
# for i in range (len(e)):
#     if e[i]>=0:
#         positive_list.append(e[i])
# print(positive_list)   
# Multiple each element in  the list
# a=[10,20,30,40,50,60]
# m=int (input("Enter the value to be mulitiplied:"))
# After_multiplication = []
# for i in a :
#     After_multiplication.append(i*m)
# print(After_multiplication)     

# Write a program to find the average of numbers in a list 
# numbers=[1,2,3,4,5,6]
# l=len(numbers)
# s=sum(numbers)
# print("The average of above list values is :",s/l)

# Count how many positive , negative and zero values are in a list

# numbers=[1,8,-5,-6,0,0,4,-8,-7,7,0,3]
# positive_cnt=0
# negative_cnt=0
# zero_cnt=0
# for i in range (len(numbers)):
#     if numbers[i]>0:
#         positive_cnt+=1
#     elif numbers[i]==0:
#         zero_cnt+=1
#     else :
#         negative_cnt+=1
# print("The number of positive values in the list is:",positive_cnt)                
# print("The number of zero values in the list is:",zero_cnt)  
# print("The number of negative values in the list is:",negative_cnt) 
 
