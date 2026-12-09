#Q1. Marks record
marks=[78,85,62,90,71]
print("Wholw List:",marks)
print("First Mark:",marks[0])
print("Last Mark:",marks[4])
print("No.of.marks:",len(marks))

#Q2. Numbered fruit list
fruits=["apple","banana","mango","grapes"]
for i in range(len(fruits)):
    print(i+1,fruits[i])

#Q3. Read marks from the user
n=int(input("Enter how many marks you want to enter:"))
marks=[]
for i in range(n):
    m=int(input("Enter mark:"))
    marks.append(m)
print("Marks List:",marks)

#Q4. Correct a record
marks=[78,85,62,90,71]
marks[2]=95
marks.append(98)
print(marks)

#Q5. Weekly sales total
sales=[1200,850,920,1500,700]
total=0
for i in sales:
    total=total+i
print("Total Sales:",total)

#Q6. Average sales
sales=[1200,850,920,1500,700]
total=0
for i in sales:
    total=total+i
average=total/len(sales)
print("Total Sales:",total)
print("Average:",average)

#Q7. Hottest day
temperature=[31, 29, 34, 36, 30]
high=temperature[0]
for temp in temperature:
    if temp>high:
        high=temp
print("Highest temperatue:",high)

#Q8. Coldest day
temperature=[31, 29, 34, 36, 30]
low=temperature[0]
for temp in temperature:
    if temp<low:
        low=temp
print("lowest temperatue:",low)

#Q9. Even and odd count
numbers=[12, 7, 9, 20, 5, 8]
odd=0
even=0
for i in numbers:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("Odd Count:",odd)
print("Even Count:",even)

#Q10. Students who passed
marks=[78, 45, 90, 33, 67, 82]
count=0
for i in marks:
    if i>=60:
        count+=1
print("Count:",count)

#Q11. Find a roll number
roll_numbers = [101, 105, 102, 108, 103]
search = int(input("Enter roll number: "))
if search in roll_numbers:
    position = roll_numbers.index(search)
    print("Position:", position + 1)
else:
    print("Not found")

#Q12. Count a candidate's votes
votes=["A","B","A","C","A","B"]
count=0
for i in votes:
    if i=="A":
        count+=1
print("Count of A:",count)

#Q13. All positions of a value
num=[4,2,4,7,4]
for i in range(len(num)):
    if num[i]==4:
        print("Position:",i+1)

#Q14. Waiting queue
queue=["Ravi","Meena","Karan"]
queue.append("Asha")
queue.insert(0,"Divya")
served=queue.pop(0)
print("Served:",served)
print("Waiting:",queue)

#Q15. Fix sensor readings
readings=[12, -5, 8, -1, 20]
for i in range(len(readings)):
    if readings[i]<0:
        readings[i]=0
print("Updated Readings:",readings)

#Q16. Square areas
square=[1,2,3,4,5]
areas=[]
for i in square:
    area=i*i
    areas.append(area)
print("Area:",areas)

#Q17. Split even and odd
numbers=[10, 15, 22, 7, 8, 9]
odd=[]
even=[]
for i in numbers:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Odd:",odd)
print("Even:",even)

#Q18. Reverse a list
numbers=[1,2,3,4,5]
reverse=[]
for i in numbers:
    reverse.insert(0,i)
print("Reverse numbers:",reverse)

#Q19. Students in both clubs
Python=["Asha","Ravi","Meena","Karan"]
Ai=["Meena","Divya","Ravi"]
common=[]
for i in Python:
    if i in Ai:
        common.append(i)
print("Common students:",common)

#Q20. Remove duplicate registrations
rollno=[101, 105, 102, 105, 103, 101]
org=[]
for i in rollno:
    if i not in org:
        org.append(i)
print("Orginal List:",org)

#Q21. The number that appears once
nums=[4,1,2,1,2]
for i in nums:
    if nums.count(i)==1:
        print("Number appear once:",i)

#Q22. Second highest score
scores=[45,88,67,90,82]
highest=0
second=0
for score in scores:
    if score>highest:
        second=highest
        highest=score
    elif score>second:
        second=score
print("Second highest score:",second)



