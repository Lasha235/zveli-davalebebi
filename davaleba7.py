# 1

n = int(input('შეიყვანეთ თქვენი რიცხვი: '))
print(n*1)
print(n*2)
print(n*3)
print(n*4)
print(n*5)
print(n*6)
print(n*7)
print(n*8)
print(n*9)
print(n*10)

# 2

for i in range(50):
    if i % 3 == 0 and i % 5 == 0:
        print('FizzBuzz')
    elif i % 3 == 0:
        print('Fizz')
    elif i % 5 == 0:
        print('Buzz')
# 3

n = int(input('შეიყვანეთ თქვენი რიცხვი: '))
star = '*'

for i in range(1, n+1, -1):
    print(star * i)

# 4
n = 0

num1 = int(input('შეიყვანეთ პირველი რიცხვი: '))
num2 = int(input('შეიყვანეთ მეორე რიცხვი: '))

for i in range(num1, num2):
    if i % 2 == 0:
        n += i
print(n)