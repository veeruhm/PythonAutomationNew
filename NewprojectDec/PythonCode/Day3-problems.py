'''
def getmaximumvalue(numbers):
    max = numbers[0]
    for ele in numbers:
        if ele > max:
            max = ele
    print(max)

list1 = [8,4,5,6,7]
getmaximumvalue(list1)

list = [8,4,5,6,7]
max_val = max(list)
print(max_val)
'
def getSquareOfMax(numbers):
    max = numbers[0]
    for ele in numbers:
        if ele > max:
           max = ele
    print(max)
    return max * max
list2 = [8,4,5,6,7,10]
sq = getSquareOfMax (list2)
print(sq)

def listofprimenumbers(number):
    primelist = []
    for num in range (1,number,1):
        factor_count = 0
        for num1 in range (1,num+1,1):
            if num % num1 ==0:
                factor_count = factor_count+1
        if factor_count == 2:
            primelist.append(num)
    return primelist
print(listofprimenumbers(25))

A = int(input("Enter a number: "))
count = 0

for i in range(1, A + 1):
    if A % i == 0:
        count = count + 1

if count == 2:
    print(A, "is a prime number")
else:
    print(A, "is not a prime number")

n = int(input("Enter a number: "))
original = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")

n = int(input("Enter a number: "))
reverse = 0
original = n

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10
if original == reverse:
    print("the number is palindrome")
else:
    print("the number is not palindrome")

def ispalindrome(n):
    reverse = 0
    original = n
    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10
    if original == reverse:
        print('palindrome')
    else:
        print('not palindrome')
ispalindrome(121)

def ispalindrome(n):
    reverse = 0
    original = n
    while n >0 :
        digit = n % 10
        reverse = reverse * 10 +digit
        n = n//10
    return original == reverse

numbers = [121,131,144,151,188,171]
palindromes =[]
nopalindrome = []

for num in numbers:
    if ispalindrome(num):
        palindromes.append(num)
    else:
        nopalindrome.append(num)
print(palindromes)
print(nopalindrome)

name = (input('Enter your name : '))
print(name)

a = 5
b = 10
print("the product is : ", a*b)

age = int(input("enter your age:"))
future_age = age + 5
print(f"age after 5 years is :",future_age)

n = int(input("enter a number: "))

if n >=1:
    print('positive')
else:
    print('negative')


age = int(input("enter a your age: "))

if age >= 18:
    print('eligible for voting')
else:
    print('not eligible for voting')


n = int(input("enter a number: "))

if n % 5 ==0:
    print("divisible by 5")
else:
    print("not divisible by 5")

for num in range(1,11,1):
    print(num)
for num in range(2,21,2):
    print(num)

i = 10
while i >=1:
    print(i)
    i = i-1

i = 1
while i<=9:
    print(i)
    i = i+2


n = int(input("Enter a number: "))
count = 0
while n >0:
    count = count + 1
    n = n // 10
print("number of digits :", count)

n = int(input("enter a number :"))
sum_of_digits = 0
while n > 0:
    digit = n % 10
    sum_of_digits = sum_of_digits + digit
    n = n//10
print("sum of digits : ", sum_of_digits)

n = int(input("enter a number : "))
original = n
reverse = 0

while n >0:
    digit = n % 10
    reverse = reverse*10 + digit
    n = n//10
if original == reverse:
    print("the number is palindrome")
else:
    print("the number is not palindrome")

def ispalindrome(n):
    original = n
    reverse = 0
    while n >0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n//10
    return original == reverse

numbers = [121,133,131,144,141,155,151]
palindrome = []
notpalindrome = []

for num in numbers:
    if ispalindrome(num):
        palindrome.append(num)
    else:
        notpalindrome.append(num)
print(palindrome)
print(notpalindrome)

'''

n = int(input("Enter a number: "))
count =0

for i in range(1,n+1):
    if n % i ==0:
        count = count+1
if count ==2:
    print("not a prime number")
else:
    print("prime number")