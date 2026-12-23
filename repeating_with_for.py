#Looping through numbers in a range from Python All-in-One for dummies

#if you know how many times you want a loop to repeat, use the following syntax
# for x in range(y):
#     do this
#     do this
# un-indented code is executed after the loop
#Replace x with any variable name of your choosing. Replace y with any number or range of numbers.


# for x in range(7):
#     print(x)
# print("All done")


# for x in range(1,10):
#     print(x)
# print("All done")


# for i in range(1,25):
#     print(i)


#Looping through a string
# for x in "snorkel":
#     print(x)
# print("All done")

for greeting in "hi there":
    print(greeting)


#The string doesn't have to be a literal string
#It can be the name of any variable that contains a string
my_word = "snorkel"
for x in my_word:
    print(x)
print("Done")



#LOOPING THROUGH A LIST
#lists is a any group of items, separated by commas, inside square brackets.
for x in ["The" , "rain" , "in" , "Spain"]:
    print(x)
print("Done")


fruits = ["Bananas" , "mangoes" , "apples", "watermelon" , "grapes"]
for fruit in fruits:
    print(fruit)
print("are sweet")


fruits = ["Bananas" , "mangoes" , "apples", "watermelon" , "grapes"]
for fruit in fruits:
    print(fruit)
    print("are sweet")

seven_names = ["Carson" , "Green" , "Marlon" , "McDermitt" , "Bright" , "Jordana" , "Bob"]
for name in seven_names:
    print(name)
print("And Carla too")


#BAILING OUT OF A LOOP
#The syntax
#for x in items:
#if condition:
#  [do this...]
#  break
#do this
#The square brackets in this example aren’t part of the code. They indicate that
#what is between the brackets is optional. 
answers = ["A" , "B" , "C" , "D"]
for answer in answers:
    if answer == "":
        print("Incomplete")
        break
    print(answer)
print("Loop is done")



answers = ["A" , "B" , "" , "D"]
for answer in answers:
    if answer == "":
        print("Incomplete")
        break
    print(answer)
print("loop is done")


#LOOPING WITH CONTINUE

answers = ["A" , "C" , "", "D"]
for answer in answers:
    if answer == "":
        print("Incomplete")
        continue
    print(answer)
print("Loop is done")



#NESTING LOOPS
#outer loop
for outer in ["First" , "Second" , "Third"]:
    print(outer)
    #Inner loop
    for inner in range(3):
        print(inner + 1)
print("Both loops are done")
#out of both loops here















#Not from the python for dummies
#rewrite it using for loop to give exact same results = MY CAT 1 which I failed
i = 3
while i < 8:
    print(i)
    i += 1

for x in range(3,8):
    print(x)


#for i in range(2,6): 
# print i , what would it print and write the same output as a while loop

i = 2
while i < 6:
    print(i)
    i += 1

#What does this print? total equals 0, then for n in range(1, 5), total plus equals n, and after the loop, print(total).
total = 0
for n in range(1,5):
    total += n
print(total)

#count equals 10, then while count is greater than 6, print(count), 
# then count minus equals 1. What does it print? And can you write it as a for loop?
for i in range(10, 6, -1):
    print(i)




#supermarket shopping, online shopping
prices = [50, 120, 30, 200]
total = 0
for price in prices:
    total += price
print(total)
#It prints 400, the sum of all four prices.

