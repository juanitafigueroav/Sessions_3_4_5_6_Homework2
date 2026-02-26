from random import randint #From memory random imports a random integer.
num = 0 #our counter
while num < 10: #keepp executing as long as num is less than 10
    print(num)
    num = num + 1 #this keeps the loop would never stop
    #num += 1

#You start with 1,000,000of money and spend a random amount.
#You stop when you run out of money.

money = 1000000
it = 0 #counter of how much you are spending.
while money >0:
    spend = randint(1,10000) #randomly spend between a and b
    it = it +1 #how many spending rounds happened
    print(f"Iteration {it}: I am spending {spend}")
    money=money-spend #money keeps decreasing

