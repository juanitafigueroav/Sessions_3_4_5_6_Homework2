#first type: simple if

try: #allows us to put exceptions
    num = input("give me a number pls")
    num= int(num)
    #check if number is odd
    if num % 2 == 1:
        print("odd number:", num)
    else:
        print("even number:", num)
except ValueError:
    print("that is not a number")

# third option, compelx if
a = 10
b = 20
if a>b:
    print(a,"is greater than", b)
elif a == b: #else if
    print(a, "is equal to", b)
else:
    print(a, "is less than", b)