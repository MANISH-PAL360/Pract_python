def count(n):
    n = abs(n)
    
    if n == 0:
        return 1
    count =0

    while n>0:
        count+=1
        n = n//10
    return count

num = int(input("Enter a number:"))
print("Total digits in",num,"is",count(num))    