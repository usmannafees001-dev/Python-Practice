# conditional statments syntax(if,elif,else)
age=16
if age>=18:
    print("yes he can apply for id card")
else:
    print("he is not eligible for that right now")
# next step is about elif statment 
light="green"
if light=="red":
   print("stop")
elif light=="green":
    print("can go")
elif light=="yellow":
    print("look")
else: # if none of the conditions are true than it will run the else condition
    print("colour is not indentified")

print("end of code here")

num1=5
if num1>=2:
    print("greater than 2")# here it will check the if condtitions 
if num1>=3:
    print("greater than 3")# here also 

# here it will check the first (if) after that elif condition
# and condition first is true than it wil not move further
num2=7
if num2>=3:# here it will check the first condition if first condition is true than it will not move further
    print("greater than 3")
elif num2>=4:
    print("greater than 4")
print("end of code here")

age1=17
if age1>=18:
    print("he is eligible for test")
else:
    print("he cannot attempt this test") # the spaces i have put before the print is called indentation
print("end of code here")
# check the grades of student on the basis of their numbers
name=input("ENTER THE STUDENT NAME : ")
marks=int(input("ENTER THE MARKS OF STUDENT : "))
if marks>=70 and marks<=80:
    print("  B grade")
elif marks>=81 and marks<=85:
    print("  A grade")
elif marks>=90 and marks<=95:
    print("  A+ grade")
else:
    print("student failed in this subject")
print("end of code here")

# nesting means put another condition in  existing condition
age3=80
if age3>=20:
    if age3>=80:
     print("cannot drive")
    else:
        print("can drive")
else:
    print("can drive")
qualification="MASTERS IN TECH"
if qualification=="MASTERS IN AI":
    print("he is eligible for this job")
elif qualification=="MASTERS IN CS":
    print("he is not eligible for this job")
else:
    print("his standerd not matching the criteria")

print("your code ended here")

number=int(input("ENTER THE NUMBER:"))
if number>0:
    print("you choosed positive number")
elif number<0:
    print("this is the negative number")
else:
    print("zero")
print("next line of code is here")
number2=int(input("ENTER YOUR NUMBER : "))
if number2%2==0:
    print("this is the even number")
else:
    print("this is the odd number")

print("new question is under this line ")

age4=int(input("ENTER THE AGE OF PERSON: "))
if age4>=18:
    print("he is eligible for vote")
else:
    print("he is nto eligible for vote")

print("next question will be about which one is bigger number ")

number11=int(input("ENTER THE 1st NUMBER:"))
number22=int(input("ENTER THE 2ND NUMBER:"))
if number11>number22:
    print("1st number is greater than 2nd number")
elif number11<number22:
    print("2nd number is greater than 1st number")
else:
    print("both numbers are equal to each other")

print("next question")

num55=int(input("ENTER THE NUMBER:"))
if num55>0:
    print("positive number")
elif num55<0:
    print("negative number")
else:
    print("zero")

print("next question is about grade on the basis of marks")
marks_of_student=int(input("ENTER THE MARKS OF STUDENT:"))
if marks_of_student>=90:
    print("A GRADE")
elif marks_of_student>=80:
    print("B GRADE")
elif marks_of_student>=70:
    print(" C GRADE")
elif marks_of_student>=60:
    print("D GRADE")
else:
    print("FAIL")