#write a python program to checks whether a number is palindrome or not
def palindrome(n):
    original = n 
    reverse = 0

    while n>0:
        reverse = reverse*10 + n%10
        n = n//10

    return reverse == original

num = int(input("Enter a number:"))
if num>=0 and palindrome(num):
    print("Yes",num,"is a palindrome number.")
else:
    print("No",num,"is not a palindrome number.")
