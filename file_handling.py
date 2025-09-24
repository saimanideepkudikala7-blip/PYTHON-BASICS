# # file=open("student1.txt","w")
# # print("FIle Created")
# # file.close()
# # # 1.read()
# file=open("student1.txt","r")
# content = file.read()
# print(content)
# file.close()

# 2.readline()=>
# file=open("student1.txt","r")
# content = file.readline()
# print(content)
# content1=file.readline
# # 3.readlines()=>
file=open("student1.txt","a")
# write,writelines
file.write("Hello c++\n")
file.write("Hello Python\n")
lines=["Hello Nandhan\n","Hello Anurag\n","Hello World\n","Hello python\n"]
file.writelines(lines)
file.close()
