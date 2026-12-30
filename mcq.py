#a=[1,2,3,4,5,6,7,8,9]
#a[: :2]=10,20,30,40,50,60
#print(a)#in slicing starts from o hence 60 has no replacable value

a=[1,2,3,4,5]
print(a[3:0:-1])#it excludes the number where it said to stop by

def func(value,values):#[44,2,3]
    var=1
    values[0]=44
t=3
v=[1,2,3]
func(t,v)
print(t,v[0])#3,44 the value passed is referance address in array

arr=[[1,2,3,4],
     [4,5,6,7],
     [8,9,10,11],
     [12,13,14,15]]
for i in range(0,4):
     # print(arr[i], pop())#pop pop out the last element


def f(i,values=[]):
     values.append(i)
     print(values)#here in function it is a default list hence the called values add on
f(1)
f(2)
f(3)

arr=[1,2,3,4,5,6]
for i in range (1,6):
     arr[i-1]=arr[i]
for i in range(0,6):
     print(arr[i],end=" ")#we are assigning valves to the previous one and it end at 6 last one is no replaced it is copied because there is no value to  replace


a={(1,2):1,(2,3):2,(4,5):3}
print(a[4,5])#3

a={'a':1,'b':2,'c':3}
print(a['a' 'b'])# we can not access two values at a 

programming=input("enter your programming name:")
p_name=programming.strip()
if p_name=='python':
     print(p_name)
elif p_name=='java':
     print(p_name)
elif p_name=='cpp':
     print(p_name)
else:
     print("wrong  programming name")

x=['A','B','C']
Y=['A','B','C']
z=[1,2,3,4]
print(x==Y)
print(x==z)
print(x!=z)#it compare values not address


#bodmas
a=50
b=30
c=20
d=10
print((a+))