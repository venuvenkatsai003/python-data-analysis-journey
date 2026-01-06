#control statements are used to control the flow of the program
#if statement
a = 33
b = 200
if b>a:
    print("b is greater than a")

if a>0:
    print("a is a positive number")
    if b>0:
        print("b is also a positive number")

logged_in = True
if logged_in:
    print("Welcome back, user!")

string = "he"
if string:
    print("The string is not empty")

value=-3
if value:
    print("The value is non-zero")


# if...else statement
a = 33
b = 200
if b>a:
    print("b is greater than a")
else:
    print("b is not greater than a")

#nested if...else statement
x = 41
if x>10:
    print("x is greater than 10")
    if x>20:
        print("x is also greater than 20")
    else:
        print("x is not greater than 20")

#elif statement
a = 33
b = 33
if b>a:
    print("b is greater than a")
elif a==b:
    print("a and b are equal")
else:
    print("b is less than a")

# if...elif...else statement
a = 33
b = 33
if b>a:
    print("b is greater than a")
elif a==b:
    print("a and b are equal")
else:
    print("b is less than a")

#short hand if...else statement
a = 2
b = 330
print("A") if a>b else print("B")

#match statement
#it is similar to switch case in other languages
day="Monday"
match day:
    case "Monday":
        print("Today is Monday")
    case "Tuesday":
        print("Today is Tuesday")
    case "Wednesday":
        print("Today is Wednesday")
    case _:
        print("Another day")

match day:
    case "Monday" | "Tuesday" | "Wednesday":print("weekdays")

#we can even add if statement
month=6
match day:
    case "Monday" | "Tuesday" | "Wednesday" if month==6:
        print("It's a weekday in June")
    case _:
        print("Another day")