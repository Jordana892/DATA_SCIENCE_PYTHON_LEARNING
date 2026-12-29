#Defining a function
#Chapter 8 - Crash course python No Starch Press


def greet_user():
    """Display a simle greeting"""
    print("Hello!")

greet_user()

#Passing information to a function
def greet_user(username):
    """Display a simple greeting"""
    print(f"Hello, {username.title()}!")

greet_user('jesse')
greet_user('dorothy')
greet_user('bela')


#Arguments and parameters

#Write a function called display_message() that prints one 
# sentence telling everyone what you are learning about in this chapter. Call the
#function, and make sure the message displays correctly.


# def display_message(concept):
#     """Python concepts"""
#     print(f"I am learning about {concept()} in Python programming language")
# display_message(concept)

def display_message():
    """Display a message about what I"m learning"""
    print("I am learning about functions in python programming language")

display_message()


#Favorite Book: Write a function called favorite_book() that accepts one
#parameter, title. The function should print a message, such as One of my
#favorite books is Alice in Wonderland. Call the function, making sure to
#include a book title as an argument in the function call.

def favorite_book(title):
    """Displaying favorite book"""
    print(f"One of my favorite books is {title.title()}")

favorite_book("alice in wonderland") 



#PASSING ARGUMENTS

#POSITIONAL ARGUMENTS

def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('hamster', 'harry')

#output
#I have a hamster.
#My hamster's name is Harry.


#MULTIPLE FUNCTION CALLS

def describe_pet(animal_type, pet_name):
    """Display information a bout a pet"""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet("dog", "Willie")
describe_pet("hamster" , "harry")


#Order matters in positional Arguments
def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('harry', 'hamster')

 #The order of the arguments in your function call matches the order of the parameters in the function's definition.


#KEYWORD ARGUMENTS
#A keyword argument is a name-value pair that you pass to a function.
def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(animal_type='hamster', pet_name='harry')



#DEFAULT VALUES
#When writing a function, you can define a default value for each parameter.




