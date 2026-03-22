# 1

multiply = lambda a, b: a * b

print(multiply(3, 4))

# 2

nums = [5, 12, 17, 8, 3, 19, 25]

result = list(filter(lambda x: x > 10, nums))
print(result)

# 3

check = lambda x: "დადებითი" if x > 0 else ("უარყოფითი" if x < 0 else "ნული")

print(check(5))
print(check(-3))
print(check(0))

# 4

nums = [2, 4, 6, 8, 10]

result = list(map(lambda x: x * 3, nums))
print(result)

# 5

operations = {
    "subtract": lambda a, b: a - b,
    "divide": lambda a, b: a / b,
    "power": lambda a, b: a ** b
}

print(operations["subtract"](20, 4))
print(operations["divide"](20, 4))
print(operations["power"](20, 4))

# 6

students = [("გიორგი", 85), ("ანა", 92), ("ლუკა", 78), ("მარიამ", 95)]

sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

# 7

def sum_n(n):
    if n == 1:
        return 1
    return n + sum_n(n - 1)

print(sum_n(5))

# 8

def digit_sum(n):
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)

print(digit_sum(345))

# 9

def list_sum(lst):
    if not lst:
        return 0
    return lst[0] + list_sum(lst[1:])

print(list_sum([1, 2, 3, 4]))

# 10

def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)

print(power(2, 3))