# 1

fruits = ["ვაშლი", "ბანანი", "ატამი", "ფორთოხალი", "ყურძენი"]

print("პირველი ხილი:", fruits[0])
print("ბოლო ხილი:", fruits[-1])
print("ბოლოდან მესამე:", fruits[-3])
print("მეორედან ბოლომდე:", fruits[1:])

# 2

colors = ["წითელი", "ლურჯი", "მწვანე", "ყვითელი", "ნარინჯისფერი"]

colors[0] = "თეთრი"
colors[2] = "ვარდისფერი"
colors[-1] = "შავი"

print(colors)

# 3

students = ["გიორგი", "ნინო", "დავითი", "მარიამი", "ლუკა"]
grades = [85, 90, 78, 92, 88, 76, 95, 89]


print("სტუდენტების სიის სიგრძე:", len(students))
print("ბოლო სტუდენტი:", students[len(students) - 1])
print("ბოლოდან მეორე:", students[len(students) - 2])
print("მე-3 ქულა:", grades[2])
print("ბოლო ქულა:", grades[-1])
grades[0] = 100
print("საშუალო 4 ქულა:", grades[2:6])
print("პირველი 2-ის გარდა:", grades[2:])
print("ქულების სიის სიგრძე:", len(grades))
print("მაქსიმალური ქულა:", max(grades))
print("მინიმალური ქულა:", min(grades))
print("ქულათა ჯამი:", sum(grades))