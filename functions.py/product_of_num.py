#write a python function to find the product of digits of number
def prod(n):
    n = abs(n)
    product = 1

    if n == 0:
        return 0

    while n>0:
        digit = n%10
        product = product*digit
        n = n//10
    return product

num = int(input("Enter a number:"))
print("Product of the digits of",num,"is",prod(num))    
    