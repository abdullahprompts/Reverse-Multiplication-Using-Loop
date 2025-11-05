'''Reverse Multiplication Table using While Loop'''
n= input("Enter a number: ")
h=10
while h>=1:
    print(n,"x",h,"=",int(n)*h)
    h-=1

'''Reverse Multiplication Table using For Loop'''
b = int(input("Enter a number:"))
for j in range(10,0,-1):
     print(b,"x",j,"=",int(b)*j)