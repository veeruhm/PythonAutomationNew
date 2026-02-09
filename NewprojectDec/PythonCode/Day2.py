'''
name_of_student = 'Veer'
print(name_of_student)
print(type(name_of_student))
type_of_var = type(name_of_student)
print(type_of_var)

name_of_student1 = "Ram","Shyam"
print("value :", name_of_student1, "and type of variable is : ", type(name_of_student1))

name_of_student2 = "Shyam"
print("value :", name_of_student2, "and type of variable is : ", type(name_of_student2))

name_of_student3 = "Veer"
print("value :", name_of_student3, "and type of variable is : ", type(name_of_student3))

#List
name_of_students = ["Ram", "Shyam", "Veer"]
print("value :", name_of_students, " and type of variable is : ", type(name_of_students))

name_of_students = ["Ram", "Shyam", "Veer"]
print(f" first element is : {name_of_students[0]} and type of variable is {type(name_of_students[0])}")

name_of_students = ["Ram", "Shyam", "Veer"]
print(f"first element is : {name_of_students[0]}")
size = len(name_of_students)
print(f"length of the list is : {size}")
print(f"last element is : {name_of_students[size-1]}")

name_of_students = ["Ram", "Shyam", "Veer"]
name_of_students.append("Mayank")
print(f"first element is : {name_of_students[0]}")
size = len(name_of_students)
print(f"length of the list is : {size}")
print(f"last element is : {name_of_students[size-1]}")

name_of_students = ["Ram", "Shyam", "Veer"]
print("the second element before update is : ", name_of_students[1])
name_of_students[1] = "Ramesh"
print("the second element after update is : ", name_of_students[1])
print("the second element before delete is : ", name_of_students[1])
name_of_students.remove("Ramesh")
print("the second element after delete is : ", name_of_students[1])

#tuple

country_code_tuple = ("IN", "US", "UK", "IN", "US")
print(f"the value of tuple is : {country_code_tuple}, and type is: {type(country_code_tuple)}")
cnt = country_code_tuple.count("IN")
print(f"the count is : {cnt}")

#SET
country_code_set = {"IN", "US", "UK", "UN", "IN"}
print(f"the value of tuple is : {country_code_set}, and type is: {type(country_code_set)}")

for ele in country_code_set:
    print(ele)


A = {"0", "2", "4", "6","8"}
B = {"1", "3", "5", "7", "8"}

C = A.union(B)
print(f"the union result is :  {C}")

C = A.intersection(B)
print(f"the intersection result is :  {C}")

C = A.difference(B)
print(f"the difference result is :  {C}")

C = A.symmetric_difference(B)
print(f"the symmetric_difference result is :  {C}")


A = {"0", "2", "4", "6","8"}
B = {"0", "2", "4", "6","8"}
C = A.difference(B)
print(f"the difference result is :  {C}")

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)
print(newlist)

name = "Ram"
print(name == "Ram")
if name == "Ram":
    print("name is correct")
else:
    print("name is not correct")

employees = {"eno" : 1,"ename": "Vaidika", "company": "Google India"}
print(f" the value of dict is : {employees}, and the type of dict is : {type(employees)}")
# get me all the values of the dictionary
print(employees.get("eno"))
print(employees["eno"])
print(employees.get("ename"))
print(employees["ename"])

employees = {"eno" : 1,"ename": "Vaidika", "company": "Google India"}
for key in employees.keys():
    print(f"{key} => {employees.get(key)}")

employees = {"eno" : 1,"ename": "Vaidika", "company": "Google India"}
print("the dictionary before the pop ", employees)
popped_item = employees.pop("eno")
print("the dictionary after the pop ", employees)

employees = {"eno" : 1,"ename": "Vaidika", "company": "Google India"}
print("the dictionary before the pop ", employees)
popped_item = employees.popitem()
print("the dictionary after the pop ", employees)

thislist = ["apple", "banana", "mango"]
print(thislist)
print(f"the length of th list is: {len(thislist)}, and type of the list is : {type(thislist)}")

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]

print(f" the first item in the list is : {thislist[0]},"
      f"and last item is : {thislist[-1]},"
      f"and second last item is : {thislist[-2]}",
      f" and the the range from 2nd to 5 is : {thislist[2:5]}",
      f"first four items are : {thislist[:4]}",
      f"from second to all are : {thislist[2:]}")
if 'apple' in thislist:
    print(f"Yes, 'apple' is present in this list")

thislist = ["apple", "banana", "cherry"]
thislist[1] = 'Mango'
print(thislist)

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = "Carrot", "Grapes"
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["carrot","grapes"]
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.insert(2,"watermelon")
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.append("Orange")
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.insert(1,"Grapes")
print(thislist)


thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)

thislist = ["apple", "banana", "cherry"]
for x in thislist:
    print(x)

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
    print(thislist[i])

thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
     print(thislist[i])
     i = i + 1

thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []
for x in fruits:
    if 'a' in x:
        newlist.append(x)
print(newlist)
newlist = [x for x in fruits if 'a' in x]
print(newlist)

newlist.append(fruits)
print (fruits)
'''
