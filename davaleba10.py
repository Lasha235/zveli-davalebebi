# 1

my_list = ['apple', 'grape', 'banana', 'orange', 'pear', 'watermelon', 'pomegranite', 'peach', 'apricot', 'mango']

my_list[0] = 'mango'
my_list[-1] = 'apple'

print(my_list)

# 2

numbers = [1, 2, 3, 4]

numbers.append(5)
numbers.append(6)
numbers.append(7)

numbers.insert(2, 100)

print(numbers)

# 3

nums = [10, 20, 30, 40, 50, 60, 70, 80]

nums.remove(30)
nums.pop(4)

print(nums)

# 4

list1 = [5, 10, 15]
list2 = [20, 25, 30]

combined = list1 + list2

print("გაერთიანებული სია:", combined)
print("მაქსიმალური:", max(combined))
print("მინიმალური:", min(combined))
print("ჯამი:", sum(combined))

# 5

items = [1,2,3,4,5,6,7,8,9,10]

print("მეორე ინდექსიდან მერვემდე:", items[2:8])

print("ბოლო სამი ელემენტი:")
print(items[-3])
print(items[-2])
print(items[-1])