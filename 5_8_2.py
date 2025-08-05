#calculate simple interest

def simint(p,r,t):
    simpleINT=p*t*(r/100)
    amount=simpleINT+p
    print("the simple interest is",simpleINT)
    print("the amount is",amount)

p=int(input("the principal is = "))
r=float(input("the time is = "))
t=int(input("the rate is = "))
simint(p,r,t)


