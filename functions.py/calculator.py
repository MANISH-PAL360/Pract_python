#create a calculator using function

def add(a,b):
    return a+b
def substract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a//b

print("\nchoose the operation")
print("1.Addition")
print("2.substraction")
print("3.Multiplication")
print("4.Division")

choice=int(input("Enter your choice (1-4):"))

n1=float(input("enter 1st number:"))
n2=float(input("enter 2nd number:"))

if choice ==1:
    sum=add(n1,n2)
    print("Addition=",sum)
elif choice ==2:
    diff=substract(n1,n2)
    print("Substraction=",diff)
elif choice ==3:
    product=multiply(n1,n2)
    print("Multiplication=",product)
elif choice ==4:
    if n2!=0:
        div=division(n1,n2)
        print("Division=",div)  
else:
    print("invalid choice! try again")                  
