
#bodmas
a=50
b=30
c=20
d=10
print((a+b)*c/d)
print((a-b)*(c/d))
print((a+(b*c)/d))


for i in range(1,11):
   print(i*1,' ',i*2,' ',i*3,' ',i*4,' ',i*5,' ',i*6,' ',i*7,' ',i*8,' ',i*9,' ',i*10)
print("----------------------------------------------------------------------------------")
for i in range(11,21):
   print(i*1,' ',i*2,' ',i*3,' ',i*4,' ',i*5,' ',i*6,' ',i*7,' ',i*8,' ',i*9,' ',i*10)

for i in range(1,20,2):
    print(i,end=" ")



a=int(input("enter  a number..."))
b=int(input())
c=int(input())
gender=input("enter gender")
total=a+b+c
percentage=(total/300)*100
print(percentage)
if percentage>=65 and gender=='male':
    print("eligible")
