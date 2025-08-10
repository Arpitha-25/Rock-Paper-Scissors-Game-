import random
intake=int(input("What do you choose? Put 0 for rock, 1 for paper, 2 for scissor"))
if intake==0:
    a='rock'
elif intake==1:
    a="paper"
elif intake==2:
    a="scissor"
else:
    print("invalid input")

list=['rock','paper','scissor']
b=random.sample(list,1)

print(f"Computer chose:{b}")

if a=='rock' and b=='scissor':
    print("you win")
elif a=='paper' and b=='rock':
    print('you win')
elif a=="scissor" and b=="paper":
    print('you win')
elif a==b:
    print("DRAW")
else:
    print("you lose")