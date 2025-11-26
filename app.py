import build.module_name as build

def addtwoNums(a,b):
    return a+b


a= 5

b= 3

c= addtwoNums(a,b)
print("Sum is:",c)

a = input("Enter first number: ")
b = input("Enter second number: ")

c = addtwoNums(int(a),int(b))

print("Sum is:",c)

print("program ended")

print("Using module function to add these nums now:")

d = build.some_fn(float(a), float(b))

print("Sum is:",int(d))