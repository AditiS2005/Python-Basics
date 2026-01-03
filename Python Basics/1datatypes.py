dummy = "Hello World"
print(dummy)

print("----------------------------------------")
num=3
another_num=3.0
print(type(num))
print(type(another_num))

print("----------------------------------------")
val = True
print(type(val))
print(num)
print(another_num)
print(val)

print("----------------------------------------")
test='Apple\'s products are beautiful'
print(test)

print("----------------------------------------")
text="Hello World"
print(len(text))

print("----------------------------------------")
text="Hello Planet"
print(text[0])
print(text[4])

print("----------------------------------------")
text= "Welcome to Python"
print(text[2:5])
print(text[:2])
print(text[2:])

print("----------------------------------------")
text = "Welcome to Python!"
print(type(text))
print(type(text[2:4]))

print("----------------------------------------")
text = "heLLo worLD!"
print(text.upper())
print(text.lower())
print(text.title())

print("----------------------------------------")
text = 'hello world'
print(text.count('l'))
print(text.count('rl'))
print(text.find('o'))
print(text.find('Z'))
print(text)             
print(text.count('H')) 
print(text.find('H'))

print("----------------------------------------")
text = 'This is a beautiful world'
print(text.find('beautiful'))
print(text.count('beautiful'))   # exists only once
print(text.count('is'))  
print(text.replace('world', 'planet'))
print(text)
new_text = text.replace('world','planet')
print(new_text)
print(text)

print("----------------------------------------")
fruit = 'applllllleeeeeee'
print(fruit.replace('e','E'))
print(fruit.replace('z','E'))  

print("----------------------------------------")
msg = '   Hello World    '
print(msg)
print(msg.strip())
print(len(msg))
print(len(msg.strip()))
print(msg.count(' '))
print(msg.strip().count(' ')) 

print("----------------------------------------")
address = '102, Baker St, London'
print(address.split(','))

print("----------------------------------------")
test = 'how are you doing'
print(test.split(' '))
output = test.split(' ')
print(output)
print(type(output))

print("----------------------------------------")
first = 'Bill'
last = 'Musk'
name = first + last
print(name)
name = first + ' ' + last
print(name)
name = first + '    ' + last
print(name)
name = '{}{}'.format(first, last)
print(name)
name = '{} {}'.format(first, last)
print(name)
name = '  {}     {}  '.format(first, last)
print(name)
name = '  {}     {}  '.format(last, first)
print(name)
name = f'{first.upper()} {last.lower()}'
print(name)

print("----------------------------------------")
num1 = 3
num2 = 5
print(num1, num2)
print(type(num1), type(num2))

print("----------------------------------------")
res = num1 + num2
print(res)

print("----------------------------------------")
print(num1-num2)
print(num1*num2)
print(num2 / num1)  
print(num2 // num1)  
print(type(num2/num1))

print("----------------------------------------")
new1 = 2.1
new2 = 0.3
print(new1 + new2)
print(new1 - new2)

print("----------------------------------------")
fir = 3
sec = 0.1
print (fir + sec)