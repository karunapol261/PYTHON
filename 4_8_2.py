#tuple=immutable

mypets=("dog","cat","cow")
print(mypets)
# not possible to change tuple

#single value tuple
favpet=("dog",)
#tuple always contain comma 
print(favpet)


#empty tuple
mytuple=tuple()
print(mytuple)


#creating tuple from list
mylist=["ram",56,"FE",9.6,"SE",-23]
print(f"data of student{mylist}")
mylist1=tuple(mylist)
print(f"new tuples{mylist1}")


#accessing elements through indexing and slicing
print(mylist1[2])
print(mylist1[2:])
print(mylist1[:2])
print(mylist1[1:3])

#copy one tuple to another using assigning values

COPY=mylist1
print("copy=",COPY)

#Concatenate

falso=(mylist1 + mypets)
print(falso)

#reverse
print(mypets[-1:1])

#lenght of tuple
print(f"lenght of tuple {len(mypets)}")


marks=(32,34,26,37,38)
#add all