# # Area of circle = pi*r**4
# r = float(input("Enter r value:"))
# Area_of_circle = 3.14*r**r
# print(Area_of_circle)

#Area of triangle=0.5*b*h
# b=float(input("enter b value: "))
# h=float(input("enter h value: "))
# Area_of_triangle=0.5*b*h
# print(Area_of_triangle)

# km ->m,m-->cm 
dis =25 #km
km =dis/1000
m =dis*1000
m1 =dis/100
cm =dis*100
miles=dis*1.6

# Find the number whether it is even or odd 
# Even = 0,2,4,6,8,10,. . . .. 
# Odd =  1,3,5,7,9,11,....... 
# num= int(input("Enter num: "))
# if num%2==0:
#     print("Number is even ")
# else :
#     print("Number is odd")

# Leap year or not 
year=int(input("Enter the year: "))
if year%4==0 and year%100!=0 or year%400==0:
    print("It is a Leap year")
else:
    print("it is not a leap year")

    

