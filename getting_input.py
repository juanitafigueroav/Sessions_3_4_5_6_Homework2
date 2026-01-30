prompt = "What is your name?"
name = input(prompt)
if name == "Bob":
    print("FU Bob")
else :
    print("Nice to meet you, ", name)

prompt2 = "How old are you," + name + "?"
age = input(prompt2)
    #Will not work as the numbers; need to convert to interger
age = int(age)
print("You were born in,", 2026 - age)