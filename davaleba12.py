# 1

cities = ("თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი", "გორი")

print("სიგრძე:", len(cities))
print("პირველი:", cities[0])
print("ბოლო:", cities[-1])

if "თბილისი" in cities:
    print("თბილისი არის tuple-ში")
else:
    print("თბილისი არ არის tuple-ში")

# 2

grades = (85, 92, 78)

a, b, c = grades

average = (a + b + c) / 3

print("ქულები:", a, b, c)
print("საშუალო:", average)

# 3

people = (
    ("გიორგი", 25, "თბილისი"),
    ("ნინო", 22, "ბათუმი"),
    ("დავითი", 30, "ქუთაისი")
)

for person in people:
    name, age, city = person
    print(f"სახელი: {name}, ასაკი: {age}, ქალაქი: {city}")

# 4

numbers = (5, 2, 8, 2, 9, 2, 3, 2)

print("2 გვხვდება:", numbers.count(2), "ჯერ")
print("8-ის ინდექსი:", numbers.index(8))

# 5

original = (1, 2, 3, 4, 5)

new_tuple = ()

for i in original:
    new_tuple += (i * 2,)

new_tuple += (100,)

print(new_tuple)