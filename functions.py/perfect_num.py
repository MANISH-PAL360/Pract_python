#write a python program to checks whether a number is  a perfect number or not
#perfect number = sum of its proper divisors(excluding itself)
# 6 = 1+2+3

def is_perfect_num(n):
    if n<=1:
        return False

    total = 0

    for i in range(1,n):
        if n%i == 0:
            total += i

    return total == n    

num = int(input("Enter a number:"))

if is_perfect_num(num):
    print(num,"is a perfect number")
else:print(num,"is not a perfect number")    
