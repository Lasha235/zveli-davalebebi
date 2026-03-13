# 1

sum = 0
while True:
    num = int(input('შეიყვანეთ რიცხვი: '))
    if num > 0:
        sum += num
    if num < 0:
        print('მხოლოდ შეიყვანეთ დადებითი რიცხვები')
    if num == 0:
        print(sum)
        break

# 2

number = input('შეიყვანეთ თქვენი რიცხვი: ')
print(len(number))


# 3
PIN = '1234'
tries = 5
while True:
    user_input = input('შეიყვანეთ პინი: ')
    if user_input == PIN:
        print('შესვლა ნებადართულია!')
    if user_input != PIN:
        tries -= 1
        print(f'არასწორი PIN! დარჩა {tries} მცდელობა')
    elif tries == 0:
        print('ანგარიში დაბლოკილია!')