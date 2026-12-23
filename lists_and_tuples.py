#chapter 3 Python All-in-One for dummies
#Speeding along with lists and tuples

#LISTS - A list is any list of data items, separated by commas, inside square brackets.

scores = [88, 92, 90, 98, 84]
students = ["Mark" , "Amber" , "Todd" , "Anite" , "Sandy"]

print(scores)
print(students)

#REFERENCING LIST ITEMS BY POSITION
students_names = ["Mark" , "Amber" , "Todd" , "Anite" , "Sandy"]
print(students_names[0])

score = [88, 92, 78, 90, 84]
print(score[4])

#CAT_marks = [21, 15, 23, 28, 27, 10, 17, 18]
#print(CAT_marks[9])
#list index out of range (IndexError)

#LOOPING THROUGH A LIST
exam_grades = ["A" , "B" , "C" , "D"]
for exam_grade in exam_grades:
    print(exam_grade)
print("Done")

scores = [88, 92, 78, 59, 84]
for score in scores:
    print(score)
print("Done")

#SEEING WHETHER A LIST CONTAINS AN ITEM
students = ["Mark" , "Amber" , "Todd" , "Anita" , "Sandy"]
#Is Anita in the list?
has_anita = "Anita" in students
print(has_anita)
#Is Bob in the list?
has_bob = "Bob" in students
print(has_bob)

#Getting the length of a list using len() function
workers = ["Amara" , "Theo" , "Priya" , "Mateo" , "Juniper" , "Kenji"]
print(len(workers))

#ADDING AN ITEM TO THE END OF A LIST USING .append()
workers = ["Amara" , "Theo" , "Priya" , "Mateo" , "Juniper" , "Kenji"]
workers.append("Goober")

new_worker = "Amanda"

workers.append(new_worker)
print(workers)

#use a test to see whether an item is in a list and then append it only when the item isn’t already there. 
worker_name = "Kemei"
if worker_name in workers:
    print(worker_name + " already in the list")
else: 
    workers.append(worker_name)
    print(worker_name + " added to the list")


#INSERTING AN ITEM INTO A LIST
 #The syntax for insert() is listname.insert(position, item)
students = ["Mark", "Amber", "Todd", "Anita", "Sandy"]
student_name = "Lupe"
students.insert(0, student_name)
print(students)



#CHANGING AN ITEM IN A LIST






# 1. Import the datetime module to work with dates and times
from datetime import datetime

# 2. Define a variable holding the current timestamp
now = datetime.now()

# 3. Print a greeting message to the console
print("Hello, GitHub! Committing from Python.")

# 4. Create a list of numbers and compute their sum
numbers = [1, 2, 3, 4, 5]
print("Sum:", sum(numbers))

# 5. Write the current timestamp to a log file for tracking
with open("commit_log.txt", "w") as f:
    f.write(f"Last commit: {now}\n")