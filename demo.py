[2,2,1]#..............o(1)
b=[2,2]#----------1
c=[]#.....1
for i in b:#n
    if i in A and i not in c:
        c.append(i)
print(c)


s=[0,1,0,3,12]

for i in s:
    if i==0:#i=2 [1,0,3,12,0]
        s.remove(i)
        s.append(i)
print(s)


a=[1,2,3]
b=[2,3,4]
c=[3,4,5]
d=[]
for i in c:
    if i in a and b:
        d.append(i)
print(d)

s=[1,1,0,1,1,1,0,1,1,1,1]#conseecutive one
count=0
for i in s:
    if s[i]==s[i+1]:
       count=count+1
print(count)


   
a=[1,2,3,4,5,6,7,8,9]
a[::2]=10,20,30,40,50,60
print(a)#in slicing starts from o hence 60 has no replacable value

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
     [4,5,6,7]
     [8,9,10,11],
     [12,13,14,15]]
for i in range(0,4):
      print(arr[i],pop())#pop pop out the last element