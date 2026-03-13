# 1

number = int(input('შეიყვანეთ რიცხვი: '))

if number > 0:
    print('ეს რიცხვი დადებითია')
elif number < 0:
    print('ეს რიცხვი უარყოფითია')
else:
    print('ეს რიცხვი ნულის ტოლია')

# 2

t = int(input('შეიყვანეთ ტემპერატურა: '))

if t > 30:
    print('ძალიან ცხელა')
elif t >= 20:
    print('თბილა')
elif t >= 10:
    print('გრილია')
elif t < 10:
    print('ცივა')

# 3

num = int(input('შეიყვანეთ რიცხვი: '))

if num % 2 == 0:
    print('ეს რიცხვი ლუწია')
else:
    print('ეს რიცხვი კენტია')


# 4

age = int(input('შეიყვანეთ თქვენი ასაკი: '))

if age < 5:
    print('უფასო')
elif age <= 12:
    print('5 ლარი')
elif age <= 17:
    print('8 ლარი')
elif age >= 18:
    print('12 ლარი')
elif age >= 65:
    print('6 ლარი')