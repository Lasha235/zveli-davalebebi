# 1

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

for i in list1:
    if i in list2:
        print(i)

# 2

nums = [5, 8, 1, 9, 3, 7]

nums.sort()

second_min = nums[1]
second_max = nums[-2]

print("მეორე მინიმუმი:", second_min)
print("მეორე მაქსიმუმი:", second_max)

# 3

nums = [1, 2, 3, 4, 5]

reversed_list = []

for i in range(len(nums)-1, -1, -1):
    reversed_list.append(nums[i])

print(reversed_list)

# 4

nums = [1, 2, 3, 4, 5]

reversed_list = []

for i in range(len(nums)-1, -1, -1):
    reversed_list.append(nums[i])

print(reversed_list)

# 5

nums = [10, 20, 30, 40, 50, 60, 5, 15, 25, 35]

avg = sum(nums) / len(nums)

for i in nums:
    if i > avg:
        print(i)