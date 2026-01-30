#FOR helps us find a specific item within a list

#FOR examples
#lets print numbers 1-10
num=0 #this tells us that we start from 0. initial state of the counter
while num < 10:
    print(num)
    num=num+1
    #num +=1

for i in range (10):
    print(i)

for i in range (-10,10,2):  #intial,end,step
    print(i)

#print multiplication table
for i in range(1,11):
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")
        print()

    for j in range(i, 11): #this avoids double counting
        print(f"{i} x {j} = {i * j}")
        print()