#Arithmetic Operators
a=5
b=2

print("sum is:",a+b)
print(a-b)
print(a/b)
print(a*b)
print(a%b) #remainder
print(a**b) #a^b=5^2=25

#relational operators

a=55
b=20
print(a==b) #false
print(a!=b) #true
print(a>b) #true
print(a<b) #false
print(a<=b) #false
print(a>=b) #true

#assignment operators

num=10
num=num+10
print("num is :",num)

num=10
num+=10
print("num is :",num)

num-=10
print("sub is:",num)


#logical operators
a=50
b=20
print(not True)
print(not False)
print(not (a>b))

value1=True
value2=False
print("AND operator is:",value1 and value2)

value1=True
value2=False
print("OR operatoris :",value1 or value2)

a=50
b=50
print("and operator is:",a==b and a>=b)