# 1

for i in range(1, 11):
    for j in range(1, 11):
        result = i * j
        if result % 2 == 0:
            print(result, end='\t')
    print()


# 2

for i in range(1, 6):
    for j in range(5):
        print(i + j, end=' ')
    print()


# 3

students = ["Giorgi", "Ana", "Nikoloz"]
languages = ["Python", "JavaScript", "Java"]

for student in students:
    for language in languages:
        print(student, "-", language)

# 4

for x in range(12):
    for y in range(12):
        print(f"({x}, {y})")

# bonus

for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            print("#", end=" ")
        else:
            print("-", end=" ")
    print()