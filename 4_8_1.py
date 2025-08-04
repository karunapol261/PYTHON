#BREAK AND CONTINUE

for i in range (1,21):
    if(i==10):
        break
    print(i)

#if we write print after conntinuing with same code it will run with same code and if we write it on new fresh line it will be start ne cmnd
for i in range (1,5):
    if(i==4):
        continue
        print(i)


#STIMULATE TEMPERATURE

import random
for i in range(1,10):
    temperature = random.randint(0,40)
    print(f"reading{i}:Temperature={temperature}'c")
    if temperature<=5:
     print("low temp")
     break