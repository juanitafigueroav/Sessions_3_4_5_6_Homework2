try:
    prompt2 = "how old are you," + name + "? "
    age = input(prompt2)
    #convert to int
    age=int(age)
    print("you were born iin,", 2025 - age)
    primt("nice knowing you")
    a=7/8
except ValueError:
    print("sorry,", name, "but there is not a number")
except NameError:
    print("sorry that is not a valid name for print")
except:
    print("all other exceptions go here!")