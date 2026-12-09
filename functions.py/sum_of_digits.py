#write a python program to find the sum of the digits
def sum(n):

    total=0

    while n>0:
        total = total + n%10
        n = n//10
    return total 

num = int(input("Enter a number:"))

print("Sum of digits of ",num, "is", sum(num))   