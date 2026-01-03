print("\n Arithematic Opetators")
print("\n")

num1 = 3
num2 = 5
print(num1, num2)
print(type(num1), type(num2))
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num2 / num1)   
print(num2 // num1)  
print(num2 % num1)

print("----------------------------------------")

print(3 ** 2) 
print(9 // 3)
print(8 // 3)
print(7 // 3)
print(6 // 3)
print(9 % 3)
print(8 % 3)
print(7 % 3)
print(6 % 3)
print(5 * 4 + 1)         
print(1 + 5 * 4)          
print(5 * (4 + 1) ) 

print("----------------------------------------")
print("\n Comparision Operators")

print(2 == 2)  
print(2 == 1)
print(3 != 2)
print(3 > 2)
print(3 < 2)
print(3 >= 3)
print(3 >= 2)
print(3 <= 2)

print("----------------------------------------")
print("\n Assignment Operator")
num = 4
print(num)
num += 1   
print(num) 
num = 4
num *= 2
print(num)
num = 4
num /= 2
print(num)

print("----------------------------------------")
print("\n Logical Operators")
print(True and True)
print(True and False)   
print(False & False)   
print(True or True)   
print(True or False)
print(False | False) 
print(not True)
print(not False)

print("----------------------------------------")
x = 5
print(x > 4 and x < 6)
print(x > 3 or x < 4)
print(not(x > 3 and x < 10))

print("----------------------------------------")
print(abs(-2))
print(abs(-2.1))
print(round(3.45))
print(round(-3.95))
print(round(3.46, 1))  
print(round(3.469, 1))  
print(round(3.469, 2))

print("----------------------------------------")
new1 = 2.1
new2 = 0.3
print(new1 + new2)
print(new1 - new2)

print("----------------------------------------")
print("Type Casting- converting string to integers")


a = '2'
b = '3'
print(a, type(a))
print(b, type(b))
print('Addition = ', a+b)   # because this is string + string, the output will be simple concatenation of the digits i.e. output will be 23 instead of 5

print()                     # Leaves a blank space in output

a = int(a)
b = int(b)
print(a, type(a))       # here you'll get output as int
print(b, type(b))       # here you'll get output as int
print('Addition = ', a+b)

print("----------------------------------------")
num = 'True'
print(type(num))
num = bool(num)
print(type(num))

print("----------------------------------------")
num = input('enter some integer  -  ')  
print(num)
print(type(num))

print("----------------------------------------")
num = input('Enter some number --- ')    
new = int(num)           

print("----------------------------------------")
num1 = input('Enter first number:  ')
num2 = input('Enter second number:  ')
print(num1 + num2)    # this will simply append the two numbers one after the other
print(int(num1) + int(num2))

print("----------------------------------------")
print("\n If-else based comparision")

height = 176
if height < 140:
    print('too short')
elif height < 180:
    print('height is ok')
else:
    print('too tall')

print("----------------------------------------")
is_subscribed = False
if is_subscribed:              # Read it like - if True do THIS else do THAT
    print('Thank you for the subscription!')  
else:
    print('Please subscribe')

print("----------------------------------------")
x = 3
y = 4
 
if x < y and x + y > 5:
    print('both statements are true')
 
if x < y or x > y:
    print('one of the statement is true')
 
if x < y and not x + y < 5:
    print('both the statements must be true')

print("----------------------------------------")
x = 7
if x > 10:
    print('x is greater than 10')
    if x > 20:
        print('x is greater than 20')
        if x > 30:
            print('x is greater than 30')
        else:
            print('x is smaller than 30')
    else:
        print('x is smaller than 20')
else:
    print('x is smaller than 10')

print("----------------------------------------")
x = int(input("Enter any number within range 10: "))     # if you pass anything other than integer, it'll throw error. Because we are typecasting here itself
print(x >= 3 and x <= 10)

