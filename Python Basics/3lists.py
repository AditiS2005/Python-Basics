courses = ['ba', 'bcom', 'bsc', 'ma', 'mcom', 'msc']
print(courses)
print(type(courses))
print(courses[0])
print(courses[2])
print(courses[0:2])
print(courses[1:5])
print(courses[-1])
print(courses[-2])
print(courses[-3:-1])
print(courses[-3:])
courses.append('BE')
print(courses)
courses.insert(3, 'ME')         
print(courses)
c = 'B.Pharm'
courses.append(c)
print(courses)
new = ['11th', '12th']  
courses.append(new)
print(courses)   
print(courses[-1])
courses.extend(new)
print(courses)
courses.pop() #removes last entry
print(courses)
courses.remove('ba') # removes specific item
print(courses)

#he code below will give error It's because the sort() cannot understand how to deal with that another list inside our main list 
#courses.sort()
#print(courses)

print("----------------------------------------")
fruits = ['mango', 'apple', 'orange', 'kiwi', 'pineapple', 'papaya']
print(fruits)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)

print("----------------------------------------")
nums=[12, 4, 2, 11, 1, 100]
print(nums)
nums.sort()
print(nums)

print("----------------------------------------")
countries=['Russia', 'India', 'US', 'Japan', 'Germany', 'Italy', 'Zambia']
print(len(countries))
print(max(countries))
print(min(countries))

print("----------------------------------------")
print(len('HELLO'))

print("----------------------------------------")
nums= [8, 4, 2, 1, 16]
print(max(nums))
print(min(nums))
print(sum(nums))

print("----------------------------------------")
print("\n Iterating List")

countries = ['Russia', 'India', 'US', 'Japan', 'Germany', 'Italy', 'Zambia']
for item in countries:
    print(item)

for x in countries:
    print(x)
    print("Now  I am outsite the loop")
print('----------')
for x in countries:
    print(x)
    print("Now I am inside the for loop")

print("----------------------------------------")
for item in countries:
  print(item, len(item)) 

print("----------------------------------------")
for item in countries:
    print(item, item.upper(), len(item))

print("----------------------------------------")
for item in countries:
    print(f'{item}, {item.upper()}, {len(item)}')

print("----------------------------------------")
for item in countries:
    print(f'{item} --- {item.upper()} --- {len(item)}')

print("----------------------------------------")
for index, item in enumerate(countries):
    print(index, item)

print("----------------------------------------")
cubes=[]
for i in range(5):
    cubes.append(i**3)
    print(cubes)

print("----------------------------------------")
cubes=[]
for i in range(5):
    print("i= ",i)
    cubes.append(i**3)
    print("Number appended (i**3)=",cubes)
print()
print('Outside for loop')
print(cubes)

print("----------------------------------------")
print("\n Nested List")

fruits = [['mango','apple','pineapple'], ['sitafal', 'orange']]
print(fruits)
print(len(fruits))
print(fruits[0])
print(fruits[1])
print(fruits[0], type(fruits[0]))
print(fruits[1], type(fruits[1]))
print(fruits[0][0])
print(fruits[1][0])
print(fruits[0][2])
