#Given the gross salary of a person, calculate the net
num = float(input("gross="))
num2 = float(input("children="))

if num < 1000:
    print("net=", num - num * (0.10 - 0.01*num2))
elif 1000 <= num < 2000:
    print("net=",num - num * (0.12 - 0.01*num2))
elif 2000 <= num < 40000:
    print("net=", num - num * (0.14 - 0.005*num2))
elif 40000 <= num:
    print("net=", num - num * (0.10 - 0.005*num2))








