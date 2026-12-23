counter = 65
while counter < 91:
    print(str(counter) + "=" + chr(counter))
    counter += 1
print("all done")


#Starting while loops over with continue
#You can use if and continue in a while loop to 
#skip back to the top of the loop just as you can with for loops

import random
print("odd numbers")
counter = 0
while counter < 10:
    #get a random number
    number = random.randint(1, 999)
    if int(number / 2) == number / 2:
        #if it's an even number, don't print it.
        continue
    #otherwise, is it's odd, print it and increment the counter
    print(number)
    counter += 1
print("Loop is done")
