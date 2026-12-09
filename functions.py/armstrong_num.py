#write a python program to check whether a number is armstrong number or not.

def armstrong(n):
    original =n
    total=0
    digits=len(str(n))

    while n>0:
        digit = n%10
        total = total+digit**digits
        n = n//10

    return total == original

num = int(input("Enter a number:"))

if num>=0 and armstrong(num):
    print("yes ",num,"is an armstrong number.")
    
else:
    print("No ",num,"not an armstrong number.")
        