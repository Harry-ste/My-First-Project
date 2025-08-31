import random

map = [
    ['o','o','o','o'],
    ['o','o','o','o'],
    ['o','o','o','o'],
    ['o','o','o','o']
    ]

number = random.randint(1, 10)
print(number)
map[0][0] = 'R'
for row in map:
    #.join removes grid layout
    print(' '.join(row))
