#1
print("Hello World")
print("with python")
print("Hello World", "with python")
print("Hello \nWorld", "with python")
#2
name = "arjita"
age = 22
PI = 3.14
print(name, age, PI)
print("my name is: ", name)
print("my age is:", age-5)
# can put _name,_age, _PI as well
#3
print(type(age))
print(type(name))
print(type(PI))
num = 2
isPrime = True
print(type(isPrime))
num2 = 6
isPrime2 = False
print(type(isPrime2))
#4
#False = 123
'''this is a 
multi-line comments'''
#5 style guide
tot_price = 100 #snake_case ex
totPrice = 200 # camelCase
TotPrice = 300 #Pascel Case
#write to calculate the sum of 2 numbers
a = 3
b = 2
sum = (a+b)
print(sum)
#6 operator-arithmetic
a = 10
b = 5
print(a+b)
print(a-b)
print(a/b)#dividion
print(a*b)
print(a%b)#modulo
print(a**b)#a^
#7 relational
a = 10
b = 5
print(5 > 8)
b = 10
print(a == b)
print( a != b)
b = 5
print( a != b)
print(a == b)
print( a >= b)
#8
a = 10
#a += 5 #a = a + 5 #15
#a -= 5 #a = a-5 #5
#a *= 5 #a = a * 5 #50
#a /= 5 #a = a * 5 #2
#a %= 5 #a = a % 5 #0
a **= 5 #a = a ** 5 #100000
print(a)
#9
var = False
print(not var)#True
print(not (5 > 8))#True
print((5>3) and (3>2)) #True
print((5>3) and (3>8)) #False
print((5>13) and (3>8)) #False
print((5>13) or (3>8)) #False
print((5>3) or (3>8)) #True
x = 3
x += 5
print (x)
#10
#11
a = 10
b = 5
ans1 = 5 + 10.0
print(type(a/5))
print(type(ans1)) #float #type casting
ans2 = int(5 + 10.0)
print(type(ans2)) #int #type conversion
print(ans1, type(ans1))
print(ans2, type(ans2))
print(int("123"))
val = int("123")
print(type(val))
val = bool(10)
print(val,type(val))
val = bool(0)
print(val,type(val))
val = bool(-10)
print(val, type(val))
#12
a = input("enter value of e:")
print(a)
username = input("enter your name:")
print("Welcome", username)
#sum of 2 nums
a = int(input("enter a:"))
b = int(input("enter b:"))
sum = a+b
print(sum)
a1 = float(input("enter a:"))
b1 = float(input("enter b:"))
sum1 = a1+b1
print(sum1)
#13
# WAP to print the average of 2 numbers
a2 = float(input("enter a:"))
b2 = float(input("enter b:"))
average = (a2+b2)/2
print("average of 2 nums =", average)
















