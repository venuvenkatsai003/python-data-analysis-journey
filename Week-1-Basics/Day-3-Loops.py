#loops are used to repeat a block of code multiple times

#for loop
fruits=["apple","baanana","cherry"]
for x in fruits:
    print(x)

#range() function retuns a sequence of numbers, starting from 0 by default, and increments by 1(by default), and ends at a specified number
for x in range(6):
    print(x) #prints 0 to 5

#The range() function defaults to 0 as a starting value, however it is possible to specify the starting value by adding a parameter: range(2, 6), which means values from 2 to 6 (but not including 6)
for x in range(2,6):
    print(x) #prints 2 to 5

#the range() function can take a third parameter, which is the step size. This determines the increment between each number in the sequence.
for x in range(2, 30, 3):
    print(x) #prints numbers from 2 to 29, with a step size of 3

numbers = [1, 2, 3, 4, 5]
for x in numbers:
    for y in fruits:
        print(x, y)

#while loop
i = 1
while i < 6:
    print(i)
    i +=1

