# 1. write a program to check wheater a given year is a leap year or not

year=int(input("enter a year:"))
if ( year %4 == 0):
    print("f{year} year is a leap year")
else:
    print(f"{year} year is not a leap year")

# 2. write a program to check whether a character is vowel or consonents

char = input("enter a character:")
if char in 'aeiou':
    print(f"{char} char is a vowel")
else:
    print(f"{char}char is consonents")


# 3. write a program to determine if a number is divisible byy both 5 and 11

num = int(input("Enter a number: "))

if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by both 5 and 11.")
else:
    print(f"{num} is not divisible by both 5 and 11.")


# 4. write a program to check if a string is empty or not

str = input("enter a string:")
if(str == ""):
    print(f"{str}str is empty:")
else:
    print(f"{str}str is not empty:")


# 5. write a program to compare three number nd print the longest .

num1 = int(input("enter the first numbers"))
num2 = int(input("enter the second number:"))
num3 = int(input("enter the third number:"))

if(num1>=num2 and num1>=num3):
    print("the largest number is first:")
elif(num2>=num1 and num2 >=num3):
    print("the lrgest num is second:")
else:
    print("the largest number is third")

# 7. Write  a program whether a person is eligible to vote(age>=18).

age = int(input("enter the person age."))
if(age>=18):
    print(f"{age} person is eligible to vote.")
else:
    print(f"{age}person is not eligible for a vote")

# 8. write a program to find a miximmum of two number

num1 = int(input("enter first number:"))

num2 = int(input("enter the second number:"))
if(num1>num2):
    print("num first is a largest:")
else:
    print("num2 is a largest.")

# 9. write a program which student come to maximum marks

marks= int(input("enter the student marks:"))

if(marks>=90):
    print("Grade A")
elif(marks>80 and marks<=89):
    print("GRADE B")
elif(marks>70 and marks<=79):
    print("GRADE C")
elif(marks>60 and marks<=60):
    print("GRADE D")
else:
    print("FAIL")

# 10. write to check whether a triangle is equallateral isoscale or sealene

a=float(input("enter the length of side a "))
b=float(input("enter the lenght of side b"))
c=float(input("enter the lenght of side c"))

if(a+b>c and b+c>0 and c+a>b):
    print("the triangle is equileral:")
elif( a== b and b==c):
    print("the triangle is equilateral:")
elif(a==b and b==c and c==a):
    print("the triangle is isosceles:")
else:
    print("the triangle is scalene")


# 11.  write a programn to categorize age groups
#  0 - 12 -> child

#  13-19 -> Teenager

#  20- 59 -> Adult

#  60 + - > Senior Citize

age = float(input("enter your age:"))

if(age>0 and age<=12):
    print("CHILD")
elif(age>13 and age<=19):
    print("Teenger")
elif(age>=20 and age<=59):
    print("ADULT")
else:
    print("SENIOR CITIZEN")


# 12. write a program to check if a character is uppercase, lowercase or a digits.

char = input("Enter the character: ")

if char.isupper():
    print("UPPER CASE")
elif char.islower():
    print("LOWER CASE")
else:
    print("Not a letter or other character")

# 13. write a program to check if given number is zero , positive or negative

num = float(input("enter a number,"))

if(num>0):
    print(" the number isvpositive")
if(num<0):
    print("the number is negative")
else:
    print("the num is zero")

# 14. write a python program to check if a number is even or odd.

num = int(input("enter a number."))

if(num% 2==0):
    print("num is even")
else:
    print("num is even")


# 15. write a program to check whether a person is eligible to vote (age >=18)

age = int(input("enter the person age."))

if(age>=1):
    print("eligible for vote")
else:
    print("not eligible for vote")

# 16. write  a program to check whether a trianglle is equallaterat, isosceles or scalene.

a = float(input("enter the length of side a:"))

b = float(input("enter the lenght of side b:"))

c = float(input("enter the length of side c:"))

if(a+b>c and b+c>a and c+a>b):
    if(a==b==c):
        print("the traangle is equilateral:")
elif(a==b and  b==c and c==a):
    print("the triangle is isscales:")
else:
    print("the trangle is scalene:")


#17. write a progrm to categrize temperature :

#. <0 'c  -> freezing

#. 0-15'c -> cold

#10 -30 'c ->warm

#   >30'c -> hot

tem = float(input("enter your temperature :"))
if(tem<0):
    print("freezing")
elif(tem>0 and tem<=15):
    print("cold")
elif(tem>16 and tem<=30):
    print("warm")
else:
    print("Hot")



#write a program to calculate the area of a recrangle>
length = 10
breadth = 20

print('lenght = ', length , 'breadth = ', breadth)

area = length *breadth

print("area of reactangle is =", area)

# input()

str1 = input("enter string1:")

str2 = input("enter string2:")
print("string1 =", str1)

print("string2 = ",str2)


#Write a program to enter dgits instead os characters.


print("please ENterr the number :")

X = input()

print("entered Number is: ",X)

print("type of X is:")

print(type(X))


#Write a program to demonstrate the use of int and input function 


print("please entter number")

num1 = input()

print(" num1 =",num1)

print(type(num1))

print("converting type of num1 to int")

num1 = int(num1)

print(num1)

print(type(num1))



#write a program to demonstrate the use of unt before input

num1 = int(input("please enter number:"))

print("num1 = ", num1)

print(type(num1))

#write  a program  read the legth and breadth of rectangle fro a user and display the area os the reactangle.

print("enterlenght of rectamgle:", end='')
length  = int(input ()) #read length of rectangle
print("enter breadth of rectangle :",end = '')
breadth=int(input())

area = length*breadth # compute area of rectangle 

print("-----Deatails of rectangle ----")

print("length = ",length) #display length

print("breadth = " , breadth)

print("area of rectangle is :", area)



#Wrte  aprogram to add one integer and floatng type number

print("enter integer number:", end='')

num1 = int(input())

print("enter  Floating type number :", end='')

Num2 = float(input())

print('number1 = ', num1)

sum = num1 +Num2

print("sum = ", sum)


#write a program to display detail entered by a user,i.e name, age ,gender , and height.


name = input("enter name : ")

age = eval(input("enter gender :"))   #eval () determine input type

gender = input("enter gender :")

Height = eval(input('enter height:')) #eval determine input type

print('user detail are as follow')

print('name:', name)

print('age:',age)

print('gender',gender)

print('height',Height)



#Formating number and strings


#write a program to calculate the area os circle.


radius=int(input('Please enter the radius of circle : '))

print('radius= ',radius)

PI =3.1428

Area =PI*radius*radius

print('Area of Circle is:',Area)


#make use of formate () function and display the area os circle.

radius = int(input('please Enter th Radius of circle :'))
print('radius',radius)

PI = 3.1428

Area = PI *radius*radius 

print('Area os circle is:',format(Area,',2f'))



#


import math
base =int(input('enter the height of a right-angle triangle:'))
height = int(input('enter the height of a right - angled triangle: '))


print('triangle details ase as follow :')

print('base = ', base)

print('height = ', height)

hypothenuse = math.sqrt(base*base+height*height)

print('hypothenuse = ', hypothenuse)



#write a program to find the difference between the ASCII code of any lower case letter and its corresponding upper letter.


Char1 = 'b'

Char2='B'

print('letter\tASCII Value ')

print(Char1 ,'\t',ord(Char1))

print(Char2,'\t', ord(Char2))

print('Differnce between ASCII value of two Letter:')

print(ord(Char1),'-',ord(Char2),'=',end='')


print(ord(Char1)-ord(Char2))



#read the cost and selling price of an objectt and write aa program to find the profit earned by selling (n rupees) . The seling price is greater  than the cos price.


sp = eval(input('enter the sellling price of an object:'))
cp = eval(input('enter the cost price os an object :'))

print('----------------------------------------')

print('selling price = ',sp)

print('cost price',cp)

print('---------------------------------')

profit = sp-cp   # formula to calculate profit

print('profit earned by selling  = ', profit)



#write a program to calculate the square and cube os a number using * operator

num = eval(input('enter the number :'))

print('number =', num)

square =num*num

cube = num*num*num
print('square of a number',num , 'is', square)

print('cube of a number =', num,'is', cube)



##write a program to calculate simple interest(SI) . read the principle ,rate of interest and number of years from the user.



p= eval(input('enter prnciple amount in RS = '))  #read P

ROI = eval(input('enter rate of Interest =')) #Read ROI

year = eval(input('enter the number of year = '))  #Read year


print('principle = ',p)

print(' Rate of Interest = ', ROI)

print('Number of year = ', year)

SI = p*ROI*year/100

print('simple interest = ',SI)



# Write a program to read a temprature in Celsius from the user and cionvert it ino Fahrenheit.

Celsius= eval(input('Enter degree in celsius:'))

print('Celsus = ', Celsius)

Fahrenheit = (9/5)*Celsius+32  # convert celsius to fahrenheit

print('Fahrenheit Interest', Fahrenheit) # Print Fahrenheit



# Write a program to reverse a four -diigit number usiing % and // operator

num = eval(input('Enter four-digit number :'))

print('Entered number is:', num)

r1 = num%10

q1 = num//10

r2 = q1%10

q2 = q1//10

r3 = q2%10

q3 = q2//10

r4 = q3%10

print('Reverse of ','is:',r1,r2,r3,r4)


#write a program to calculate the distance between wo points. The formula for computing distance s 
#        (X2-X1)^2+(Y2-Y1) of under roots

#we can use 2**0.5 to  computs the square root of the expression root of Z. The progrsm below promts below prompts the user to read the coordinates of the two pont and compute the distance between them.


print('point1')

X1 = eval(input('Enter X1 coordinate: '))

Y1 = eval(input('enter Y1 coordinate: '))

print('point2')

X2 = eval(input("renter X2 coordinates :"))

Y2 = eval(input('enter Y2 coordinate :'))

L1 = (X2-X1)**2 + (Y2-Y1)**2


Distance = L1**0.5 # compute su=quare root.

print('Distace between two point is as follows')

print('(',X1,Y1,')','(',X2,Y2,')=',Distance)



# Write a program to diaplay the following table.

#       X      Y   X**Y
#      10      2   100 
#      10      3   1000
#      10      4   10000
#      10      5   100000



print('X \t Y \t X**Y')
print('10 \t 2 \t',10**2)

print('10 \t 3 \t',10**3)


print('10  \t 4 \t',10**4)

print('10 \t 5 \t',10**5)





#  Write a program to find the area and pereimeter of a rwctangle using (),i.e, the parenthesis operator

length= eval(input('Enter the lenght of Rectangle:'))

breadth= eval(input('Enter the Breadth of Rectangle:'))

print(' --------------------------')

print('Lenght =', length)

print('Breadth =',breadth)

print('-----------------')

print('Area =',length*breadth)

print('Perimeter =',2* (length+breadth))



#Wrte the folowing numeric expression in python and evaluate it.

#         2+8p/2-(P-Q)(P+Q)/2+4*(P+Q)/2

#   consider the value of variables P and Q  as 4 And 2, respectively.



P=4
Q=2

Z=(2+8*P) /2-((P-Q)*(P+Q))/2+4*((P+Q)/2)

print('(2+8*P)/2+8p/2-(P-Q)(P+Q)/2+4*(P+Q)/2)')

print('where P =',P,'and Q=',Q)

print('Answer of above expression = ' ,Z)





#write a program to read two numbers fro the user . Display the result using bitwise operator on the numbers.


numm1 = int(input("enter first number:"))

numm2 =  int(input("enter second number:"))


print(numm1,'&',numm2,'=',numm1&numm2)

















