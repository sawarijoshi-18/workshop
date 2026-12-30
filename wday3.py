#min and max element
# array=[5,3,9,2,8]
# max=min=array[0]
# for i in range(0,len(array)-1):
#     if array[i]>max:
#         max=array[i]
#     if array[i]<min:
#         min=array[i]
# print(max)
# print(min)

#second largest
# array=[5,3,9,2,8]
# array.sort()
# print(array[-2])

# #remove duplicate
# array=[3,2,3,1,2,4]
# array1=[]
# for i in array:
#     if i not in array1:
#         array1.append(i)
# print(array1)

#positive and negative
# array=[3,-2,5,6,-9,-8]
# positive=0
# negative=0
# for i in range(0,len(array)):
#     if array[i]>0:
#         positive+=1
#     else:
#         negative+=1
# print(positive)
# print(negative)

#pattern 
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,end=" ")
#     print()

# #square pattern if the no of rows and columns are same
# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(i,end=" ")
#     print()

# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(chr(64+i),end=" ")#chr is a function which convert no. into ascii value
#     print()

# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+1):
#         print(chr(96+i),end=" ")#chr is a function which convert no. into ascii value
#     print()

# #gives the square reverse pattern
# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+1):
#         print(n+1-i,end=" ")
#      print()

# #square star pattern
# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+1):
#         print('*',end=" ")
#      print()



# #ladder patern
# #patern like first row having no of rows second having one more colm and third one having one more
# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+i):
#         print(chr(64+i),end=" ")
#      print()

# #reverse ladder 
# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#      for j in range(1,n+2-i):
#         print(chr(65+n-i),end=" ")
#      print()


#triagle pattern 
# n=int(input("enter the number of rows:"))
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print()


# numbers = [4,3,2,7,8,2,1,5,5]

# list_2 = sorted(numbers)

# for i in range(len(list_2)-1):
#     if list_2[i] == list_2[i+1]:
#         print(list_2[i])
    

#inheritance
#extending property from one claass to another
#base class=a class which inherits its properties to another is called base class or parent
#derived class=a class in which  properties are inherited called as derived class or child class

#single level inheritance
# syntax =class derived class(base class):


# #single level inheritance
# class college:
#     def college_name(self):
#         print("modern college")

# class student(college):
#     def student_info(self):
#         print("name:    prashant jha")
#         print("branch:     IT")

# obj=student()
# obj.college_name()
# obj.student_info()

# #multilevel inheritance
# class College:   #first level
#     def college_name(self):
#         print("modern college")

# class Student(College):
#     def student_info(self):
#         print("sawari joshi")
#         print("IT")

# class Exam(Student):
#     def subject(self):
#       print("subject1:designe engineering")
#       print("subject1:math")
#       print("subject1:c-language")
# obj=Exam()
# obj.college_name()
# obj.student_info()
# obj.subject()

# #multiple inheritance
# class SubjMarks:
#     math=int(input("enter marks of math: "))
#     c language=int(input("enter marks of c languge: "))
#     english=int(input("enter marks of english: "))
#     daa=int(input("enter marks of daa: "))

# class PractMarks:
#     cpract=int(input("enter a practical marks of c language :"))

# class Result(SubjMarks,PractMarks):
#    # print("if student pass in both=subject and practical paper then pass")
#     def total(self):
#         if self.math>=40,self.c language>=40,self.english>=40,self.daa>=40,self.cpract>=20:
#             print("pass")
#         else:
#             print("fail")
# obj=Result()
# obj.total()

# class A:
#     def add(self):
#        c=a+b
#        print(c)

# class B:
#     def add(self):
#         c=a+b
#         print(c)
# class D(A,B):
#     def total():
    
#       a=int(input("enter a number:"))
#       b=int(input("enter a number:"))
        

# obj=D()
# obj.print()


# n=int(input("enter"))
# arr=[]
# for i in range(n):
#     var=int(input())
#     arr.append(var)
# sum=0
# for i in range(len(arr)-1):
#     if arr[i+1] in arr:
#         sum+=abs(arr[i]-arr[i+1])
# print(sum)

# import datetime
# date=datetime.datetime.now()
# print("It's now:{:%d%m%Y%H:%M:%S}",format(date))




# val=[1,2,3,4,5,6,6,4]
# print(val.index(1))
# print(val.index(2))
# print(val.index(3))
# print(val.index(4))
# print(val.index(5))
# print(val.index(6))

# s=[i*i for i in range(1,11)]
# print(s)

# val=[2**i for i in range(1,6)]
# # print(val)
# s=[i*i for i in range(1,11)]
# val2=[i for i in s if i%2==0]
# print(val2)

# #dictionary comprehension 
# square={x:x*x for x in range(1,6)}
# print(square)

# doubles={x:2*x for x in range(1,6)}
# print(doubles)
# #single line input
# a,b=[int(x) for x in input("enter 2 number:").split()]
# print("product is: ",a*b)

a,b,c=[float(x) for x in input("enter 3 float number:").split(',')]
print("sum is: ",a+b+c)