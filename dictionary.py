# # Dictionary:
# # Dictionary is a in bulit datatype , which is used to store multiple values in a single variable
# # Dictionarey stores the data in the form of key values pairs.
# # Each key is unique and works as an index  to access its corresponding value.
# # Keys are immutable(can't be changed once created) , while values can be anything (mutable).
#  # Dictionary are : Ordered(From python 3.7 version  ) , Mutable , DO not allows the duplicate key
# # Syntax:
# # My_dic={
# #     1:"value1",
# #     10.2:"value2",
# #     "key3":"value3"
# # }
# # print(My_dic)
# # # Characteristics of Dictionary:
# # # Key-value pairs:
# # # Every entry of dictionary's element is a pair: keys and values
# # A={"name":"nandhan","n1":"Anurag"}
# # print(A)
# # # keys must be immutable
# # # keys can be (valid keys):integer , float, string
# # # Crewating a dictionary:
# # # Normal  dictionary:
# # Biodata={
# #     "Name":"K.S.Manideep",
# #     "Roll no":"F1",
# #     "Branch":"CSE-AIML",
# #     "Place":"Hyderabad"
# # }
# # print(Biodata)
# # # Dictionary using  Construcrtor:
# # Biodata1 = dict(name="manideep",roll_no="F1",Branch="CSE-AIML",Place="Warangal")
# # print(Biodata1)

# # # Empty Dictionary:
# # E_D={}
# # print(E_D)

# # Accessing the dictionary:
# # To access an element we use key names inside the square brackets []or we can use get () method
# # Biodata={
# #     "Name":"K.S.Manideep",
# #     "Roll no":"F1",
# #     "Branch":"CSE-AIML",
# #     "Place":"Hyderabad"
# # }
# # # square brackets[]
# # print(Biodata["Name"])
# # print(Biodata["Roll no"])
# # print(Biodata["Branch"])

# # # using get() method
# # print(Biodata.get("Name"))
# # print(Biodata.get("Roll no" ))
# # print(Biodata.get("age"))

# # Adding and Updating Dictionary:
# # Addding:You can insert a new  key-value pair into a dictionary
# # Updating : you can update or chnage the values using existed keys in the dictionary.
# Biodata={
#     "Name":"K.S.Manideep",
#     "Roll no":"F1",
#     "Branch":"CSE-AIML",
#     "Place":"Hyderabad"
# }
# Biodata["age"]=24#adding the new key and value
# print(Biodata)
# Biodata["Place"]="Warangal"#changing or updating the existed key values.
# print(Biodata)

# Removing in dictionary:Python gives multiple ways to delete items from a dictionary
# pop(),popitem(),clear(),del(delete)
# Biodata = {
#     "Name":"Sairam",
#     "Roll no":"F1",
#     "Branch":"CSE-AIML",
#     "Place":"Charminar"
# }     
# #  pop():Removes the key value
# Biodata.pop("Roll no")
# print(Biodata)
# # popitem():Removes the last inserted item from the dictionary.
# Biodata.popitem()
# print(Biodata)
# # del(delete):Deletes the keys from dictionary. 
# del Biodata["Branch"]
# print(Biodata)

# # Clear:Removes every item from the dictionary.
# Biodata.clear()
# print(Biodata)

# # Dictionary methods:
# # Methods allow you to access dictionary data easily
# # keys(),values(),items()

# Biodata = {
#     "Name":"Sairam",
#     "Roll no":"F1",
#     "Branch":"CSE-AIML",
#     "Place":"Charminar",
#     "Role":"F1 Racer"
# }     
# # Keys():It prints only the keys of dictionary
# print(Biodata.keys())
# # values():It prints only the values of dictionary
# print(Biodata.values()) 
# # items():It prints only the keys and values of dictionary 
# print(Biodata.items())

# # updating update(): update the multiple values 
# Biodata.update ({"Role":"web developer","Place":"Hyderabad"})
# print(Biodata)

# # Loops for Dictionary:
# L=[10,20,30,40,50,60]
# for i in range (0,5):
#     print(L[i])

# L=[10,20,30,40,50,60]
# for i in L:    
#     print(i)  
    
# Biodata = {
#     "Name":"Sairam",
#     "Roll no":"F1",
#     "Branch":"CSE-AIML",
#     "Place":"Charminar",
#     "Role":"F1 Racer"
# }           
# # Loops to iterate the keys (by default the dictionary's will stores the keys value. ):

# for i in Biodata :
#     print(i)
# # Loops to iterate the keys value using values()method:
# for i in Biodata.values():
#     print(i)    
# # Loops to itearate the items  using item() method:
# for i in Biodata.items():
#     print(i)
# # Lioops to itearte the keys using keys() method:
# for i in Biodata.keys():
#     print(i)        

# # nested  Tuple:
# T=(10,(20,30),(40,50))
# print(T[1])
# print(T[1][0])

# # Nested Dictionary
Students= {
    "S1":{"Name":"Manideep","Rollno":"F1"},
    "S2":{"Name":"Nandhan","Rollno":"L6"}
    
}

print(Students["S1"])
print(Students["S2"])
print(Students["S1"]["Name"])

