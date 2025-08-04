#Dictonary
NewDict={
    "Name":"karuna",
    "roll no.":47,
    "batch":"BE",
    "course":"python"
}
print(NewDict)
#accessing elements
x=NewDict["Name"]
print(x)

#get all values
y=NewDict.keys()
print(y)

#To update paqrticular value 
NewDict.update({"course":"java"})
print(NewDict)

#adding new

NewDict["fews"]=15894

print(NewDict)

#removing 
NewDict.popitem()
print(NewDict)

users=[
    { "Name":"karuna",
    "roll no.":47,
    "batch":"BE",
    "course":"python"},

    {"Name":"riya",
    "roll no.":48,
    "batch":"BE",
    "course":"java"},

    {"Name":"ram",
    "roll no.":7,
    "batch":"SE",
    "course":"c++"}
 
]

active=[x['batch'] for x in users if x['batch']=='BE']
print(active)
be_users = [user for user in users if user['batch'] == 'BE']
print(be_users)