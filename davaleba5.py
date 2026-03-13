# 1
result = 0

while True:
    price = int(input('ფასი: '))

    if price < 0:
        print('შეცდომა! ფასი უარყოფითი არ შეიძლება')
    if price > 0:
        result += price
    elif result > 100:
        print('თქვენ მიიღეთ 10% ფასდაკლება!')
        result = result/100*90
    if price == 0:
        break

print(result)

# 2

n = 0
count = 0
while n != 1000:
    n += 10
    count += 1
    print(n)

print(f'სულ არის {count} რიცხვი')

# 3

num = int(input('შეიყვანეთ თქვენი რიცხვი: '))
n = 0
count = 0

while n < num:
    if num < 0:
        print('Error')
        break
    n += 5
    count += 1
    
    if n >= num:
        count -= 1
        print(f'მაგ რიცხვამდე არის {count} ხუთის ჯერადი რიცხვი')
        break


    

