# # name="prashant"
# # print(name[:])
# # print(name[1:])
# # print(name[:-1])
# # print(name[0:6:3])
# # print(name[:5])
# # print(name[-2])
# # #we can use member ship(in) operator for string list dictionary tuple only to check wheter it is present
# # for i in name:
# #     print(i,end=" ")

# # #remove duplicate from string
# # a="banana"
# # newa=""
# # for i in a:
# #     if i not in newa:
# #        newa+=i
# # print(newa)

# #reverse
# myname="sawari"
# mynewname=""
# for i in myname:
#     mynewname=i+mynewname
# print(mynewname)

# name1="sawari"
# n=len(name)
# for i in range(n-1,-1,-1):#we take -1 because we exclude it and we have to reaxh zero
#     print(name1[i],end=" ")

# #palindrome
# myname="racecar"
# mynewname=""
# for i in myname:
#     mynewname=i+mynewname
# print(mynewname)
# if myname==mynewname:
#     print("palindrome")
# else:
#     print("not palindrome")

# name='racecar'
# if name==name[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")


# #consonent and vowel
# name1="prashant"
# vowel=0
# consonent=0
# data=['a','e','i','o','u']
# for i in name1:
#     if i in data:
#        vowel=vowel+1
#     else:
#         consonent+=1
# print("consonents",consonent)
# print("vpwel",vowel)  
# #for unique vowels
# v=['a','e','i','o','u']
# w=input("enter the word where we will search vowel:")
# found=[]
# for i in w:
#     if i in v:
#         if i not in found:
#             found.append(i)
# print('found vowel=',found)
# print('unique vowel',len(found),'from the given word=',w)

#oops

# class new :
#     x=10
#     def display(self):
#         print('hello python')

# obj=new()
# obj.display()
# print(obj.x)


# #conatructor
# class NewClass:  
#   def __init__(self):#constructor declared
#     print("constructor always executes first")
#   def show(self):
#     print("welcome to class level programming")

# obj=newclass()#create a object
# #print(obj)
# obj.show()
# obj1=newclass()


# #parameterized constructor
# class Hod:
#   def __init__(self,name,mobile_no,email_id):
#     self.name=name
#     self.email=self.email_id
#     self.mobileno=mobile_no

#   def show(self):
#       print('name=',self.name)
#       print('age=',self.name)
#       print('roll no=',self.name)
# obj=Hod('Arjun,20202020',"sawdaesj@dj")
# obj(show)


#instance variable create separate memory for each object
class New:
   def __init__(self):
      self.a=10
obj1=New()
obj2=New()
obj3=New()
obj1.a=20
print(obj1.a)
print(obj2.a)
print(obj3.a)


#static variable
class New:
   a=10

   def __init__(self):
      self.name="prashant"

obj1=New()
obj1=New()
obj1=New()
New.a=50

class college:
   collegename="modern college"#static variable(3 separate memory)
   def __init__(self):
      self.studentname="prshant"

principal=college()#object creation
teacher=college()
acoountant=college()
print("principal=",principal.collgename,"...",principal.studentname)
print("teacher=",teaacher.collgename,"...",teacher.studentname)
print("accountant=",accountant.collgename,"...",accountant.studentname)
college.collegename="HDB"
principal.studentname="ashish"
print("principal=",principal.collgename,"...",principal.studentname)
print("teacher=",teacher.collgename,"...",teacher.studentname)
print("accontant=",accountant.collgename,"...",accountant.studentname)



#static method 
class student:
   @staticmethod
   def get_personal_detail(firstname,latname):
      print("your personal detail=",firstname,lastname):



class Student:
   def __init__(self):#constructor
   self.s_name="prashant"
   self.srollno=101  #declaring the instance variable inside the constructor

   def getdata(self):
      self.s_mb=23234552532    #declaring a instance variable inside a method

obj=student()
obj.getdata()
del obj.s_mb   #deleting the value 
obj.s_branch="cs"  #adding instance by using object 
print(obj.__dict__)#it print values in key value pair