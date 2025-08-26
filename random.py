import os
import random
#import random as rand
import time

os.system('cls')

#help(random)
#print(dir(random))

#x=random.random()
#print(x)

#print(random.random())

x=random.uniform(1,5)
print(x)

y=random.randint(1,100)
print(y)

z=random.randrange(99,100)
print(z)

colors=['red','blue','black','white','yellow','orange','gray','purple','pink']
w=random.choice(colors)
print(w)

s=random.choices(colors,k=2)
print(s)

random.shuffle(colors)
print(colors)

system_guess=random.choice(colors)
print(system_guess)
###################################################
user_guess=input('type your guess: ')

if user_guess==system_guess:
    print('congratulations! ')
else:
    print('Game Over! ')

##################################################
print('')
print('')
while True:
    user_guess=input('type your guess: ')
    if user_guess==system_guess:
        print('congratulations! ')
        break
    else:
        print('Game Over! ')

print('')
print('')

neww=['_']*len(system_guess)
print(neww)
