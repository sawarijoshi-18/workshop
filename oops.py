# def arithematic(val1,val2):
#      sub=val_1-val_2
#      add=val_1+val_2

     
#      return 



# how many types of arguments we pass
# there are four types of arguments 
# positional
# keyword
# default
# variable length argument/variable number
# positional argument
# def information(firstname,lastname):
#     print(firstname)
#     print(lastname)

# information('prashant','jha')

# def information(firstname,lastname):
#     print(firstname)
#     print(lastname)


# firstname='prashant'
# last='jha'
# information(firstname,lastname)

# default 
# def cityname(city='nashik'):
#     print(city)

# cityname('mumbai')
# cityname('pune')
# cityname()

# def citynames(*name):
#     print(name)

# citynames('pune','nagpur')

# day=input("enter a day").lower()
# if day=="sunday" and "saturday":
#     print("it is weekend")

# #wap for change calculation with respeect to total amount
# Amount=int(input("please enter amount for withdraw :"))
# print("100 notes=",Amount//10)
# print("50 notes=",(Amount%100)//50)
# print("20 notes=",((Amount%100)%50)//20)
# print("10 notes=",(((Amount%100)%50)%20)//10)
# print("5 notes=",((((Amount%100)%50)%20)%10)//5)
# print("2 notes=",(((((Amount%100)%50)%20)%10)%5)//2)
# print("1 notes=",((((((Amount%100)%50)%20)%10)%5))%2//1)


# s="Python is a High level programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

char=input("enter a character:")
if char.islower():
    print("lower")
elif char.isupper():
    print("upper")
elif char.isdigit():
    print("digit")
elif char.isalnum():
    print("symbol")0