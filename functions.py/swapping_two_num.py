#write a python program to swap two number

#swapping with the help of temparory variable
def swap(a,b):
    temp = a
    a = b
    b = temp
    return a,b

n1=int(input("enter 1st number:"))
n2=int(input("enter 2nd number:"))   
n1,n2=swap(n1,n2)

print("after swapping the number")
print("1st number:",n1)
print("2nd number:",n2)
#swapping without the help of temparory variable
def swap(a,b):
    a = a+b
    b = a-b
    a = a-b
    return a,b

n1=int(input("enter 1st number:"))
n2=int(input("enter 2nd number:"))   
n1,n2=swap(n1,n2)

print("after swapping the number")
print("1st number:",n1)
print("2nd number:",n2)

