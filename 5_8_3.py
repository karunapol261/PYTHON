#area of rectanlge
l=int(input("lenght of rect:"))
b=int(input("breadth of the rect:"))

def areaRect(l,b):
    return l*b
area=areaRect(l,b);
print("the area of rect:",area)

def infra():
    print("need to know the program")
    print('the cost is base on ',area,"sq m")

#square function

def sqr(l):
    return l*l
square=sqr(l)

print("the square is",square)
