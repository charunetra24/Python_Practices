#Positive,Negative or zero
num=int(input("Enter a number:"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("zero")
print("/n")

#Odd or even
num=int(input("Enter a number:"))
if num%2==0:
    print("Even")
else:
    print("Odd")
print("/n")

#Eligible to vote
age=int(input("Enter a age:"))
if age>=18:
    print("Eligible to vote")
else:
    print("Not Eligible to vote")
print("/n")

#divisible by 3 and 5
num=int(input("Enter a number:"))
if num%3==0 && num%5==0:
    print("divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")

#student grade
mark=int(input("Enter a mark:"))
if mark>90:
    print("Grade A")
elif mark>75:
    print("Grade B")
elif mark>60:
    print("Grade C")
elif mark>40:
    print("Grade D")
else:
    print("Fail")
print("/n")

#Largest number
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
if a>b && a>c:
    print("A is greater")
elif b>a && b>c:
    print("B is greater")
else:
    print("C is greater")
print("/n")


