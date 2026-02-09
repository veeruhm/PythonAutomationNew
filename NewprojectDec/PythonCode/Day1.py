# procedural way
# functional way
# object oriented way

'''
print("Hello")
name = "etl testing"
print(name)

print("Hello")
name = "etl testing"
print(name)

print("Hello")
name = "etl testing"
print(name)
'
# functional way
def welcome():
    print("Hello")
    name = "etl testing"
    age = 5.6

    print("name is of datatype :", type(name))
    print("age is of datatype:", type(age))
welcome()


class democlass:
    def welcome(self):
        print("Hello")
        name = "etl testing"
        age = 5.6
        print("name is of datatype :", type(name))
        print("age is of datatype:", type(age))
    def by (self):
        print("by for now")
        name = "learning automation"
        age = 7.6
        print("name is of datatype :", type(name))
        print("age is of datatype:", type(age))
obj = democlass()
obj.welcome()
obj.by()

# type casting-->converting the data type from lower to higher
age = "34"
print(type(age))

age_int = int(age)
print(type(age_int))

age_float = float(age_int)
print(type(age_float))
print("type of age in float is : ", age_float, "data type of age in float : ", type(age_float))

weight = 65.8
print(type(weight))
print("the value of weight is :",weight)
weight_int = int(weight)
print(type(weight_int))
print("the value of weight_int is :",weight_int)

print(str(weight),type(str(weight)))

#control and looping statement
country = 'ghj'
if country == 'India':
    print('I am indian')
elif country == 'usa':
    print('I am usa citizen')
elif country == 'UK':
    print('I am britanian')
else:
    print('i am not belong to any country')


for i in range(0,5):
    print (i)

for i in range(6):
    print(i)

start_val = 1
end_val = 10
for i in range(start_val, end_val, 2):
    print(i)


for i in range(2,100,10):
    if i > 50:
        break
    print(i)

name = "python"
for ch in name:
    print(ch)

num = 1
while num <= 5:
    print(num)
    num += 1

for i in range(1,11):
    print(i)

# find even and odd numbers in specified range.
for i in range(1,21):
    if i % 2 == 1:
        print(i)

# Sum of numbers in a list

numbers = [10,20,30,40]
total = 0
for num in numbers:
     total += num
print(total)


row_counts = [100, 200, 150]

total_rows = 0
for count in row_counts:
    total_rows += count

print("Total rows processed:", total_rows)

words = ["python", "sql", "testing", "etl", "data"]
count = 0
for i in words:
    if len(i)>= 4:
        count += 1
print(count)

i = 1
while i <= 5:
    print(i)
    i += 1

total = 0
num = 1

while num != 0:
    num = int(input("enter a number :"))
    total += num
print("Total :", total)

for x in "BANANA":
    print(x)


fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
    if fruit == "cherry":
        break

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    continue
  print(x)
'''




