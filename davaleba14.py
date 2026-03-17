# 1

words = ["apple", "banana", "car", "orange", "book", "computer"]

for word in words:
    if len(word) > 5:
        print(word)

# 2

nums = [1,2,2,4,6,6,7,8,10,10]

even_numbers = []

for n in nums:
    if n % 2 == 0 and n not in even_numbers:
        even_numbers.append(n)

print(even_numbers)

# 3

list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]

common = []

for i in list1:
    if i in list2 and i not in common:
        common.append(i)

print("საერთო ელემენტები:", common)
print("რაოდენობა:", len(common))

# 4

scores = {
    "Giorgi": 85,
    "Nino": 92,
    "Luka": 78,
    "Mariam": 95,
    "Dato": 88
}

sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

top3 = sorted_scores[:3]

for name, score in top3:
    print(name, score)

# 5

words = ["apple", "banana", "car", "cat", "dog", "door"]

grouped = {}

for word in words:
    first_letter = word[0]
    
    if first_letter not in grouped:
        grouped[first_letter] = []
        
    grouped[first_letter].append(word)

print(grouped)