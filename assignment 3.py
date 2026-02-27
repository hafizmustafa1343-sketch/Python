#Name: Muhammad Mustafa
#AWKUM

#Set Question
#Q:1 Create a set of your favorite 5 fruits. Add one more fruit and remove one fruit from the set. Print the final set.
fruit= {"Apple", "Banana", "Mango", "Orange", "Grapes"}
fruit.add("Kiwi")
fruit.remove("Banana")
print(fruit)

#Q:2 Write a program to find the union and intersection of the following sets:
# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
union=set1.union(set2)
intersaction=set1.intersection(set2)
print("Union=",union)
print("Intersaction=",intersaction)


#Tuple Questions
# 1. Create a tuple with 5 numbers. Print the first and last number.
numbers=(10, 20,30,40,50)
print(numbers[0], numbers[-1])

# 2: Given the tuple (10, 20, 30, 40, 50), write a program to find the sum of all elements.
tuple=(10,20,30,40,50)
print(sum(tuple))

# 3: Try to change the second element of the tuple (1, 2, 3) to 5. Observe what happens and explain why.
tup=(1,2,3)
try:
    tup[1]=5
    Exception TypeError as e:
    print("Error:", e)
#Note: Error will occur because Tuple is immutable. i:e we cannot change elements of it.


#List Questions
# 6. Create a list of 5 cities. Add one more city at the end and insert another city at the second position. Print the updated list.
cities = ["Peshawar", "Mardan", "Islamabad", "Lahore", "Karachi"]
cities.append("Quetta")
cities.insert(1, "Swat")
print(cities)

# 7. Given the list [2, 4, 6, 8, 10], write a program to double each number and store it in the same list.
nums = [2, 4, 6, 8, 10]
for i in range(len(nums)):
    nums[i] = nums[i] * 2
print(nums)


#Dictionary Questions
# 8. Create a dictionary to store student marks for 3 subjects. Print the marks of one subject
marks = {"Math": 85, "English": 78, "Science": 90}
print("English Marks:", marks["English"])

# 9. Update the marks of one subject and add a new subject with marks. Print the updated dictionary.
marks = {"Math": 85, "English": 78, "Science": 90}
marks["English"] = 82
marks["Computer"] = 88
print(marks)

# 10. Write a program to loop through a dictionary and print all keys and values in the
# format:
# Subject: Marks
for subject, mark in marks.items():
    print(f"{subject}: {mark}")

# Mini Project (Week 3)
# Student Result Manager
marks = {}

marks["Math"] = int(input("Enter Math marks: "))
marks["English"] = int(input("Enter English marks: "))
marks["Science"] = int(input("Enter Science marks: "))

total = sum(marks.values())
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Grade:", grade)

