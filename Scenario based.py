#Question 1: TechMart – Discount Calculator
price=float(input("Enter original price:"))
discount=price*10/100
final_price=price-discount
print("Final price:",final_price)

#Question 1: TechMart – Discount Calculator
numbers=list(map(int,input("Enter the numbers:").split()))
count=0
for i in numbers:
    if i%2==0:
        count+=1
print("Even numbers count:",count)

#Question 3 – Library Book Page Counter
pages=list(map(int,input("Enter the numbers:").split()))
count=0
for i in pages:
    if i>300:
        print(i,end=" ")
