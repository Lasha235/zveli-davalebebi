# 1

student = {
    'სახელი': 'გიორგი',
    'გვარი': 'ბერიძე',
    'ასაკი': 16,
    'საყვარელი საგნები': ['მათემატიკა', 'ფიზიკა', 'ინფორმატიკა']
}

student['კლასი'] = 10

print(student)

# 2

book = {
    "სათაური": "1984",
    "ავტორი": "George Orwell",
    "გამოცემის წელი": 1949,
    "გვერდების რაოდენობა": 328
}

del book["გამოცემის წელი"]
print(book)
book.popitem()
print(book)

# 3

car = {
    "მარკა": "Toyota",
    "მოდელი": "Corolla",
    "წელი": 2018,
    "ფერი": "თეთრი"
}

car["წელი"] = 2022
print("გასაღებები:", car.keys())
print("მნიშვნელობები:", car.values())
print("წყვილები:", car.items())

# 4

school = {
    "student1": {
        "სახელი": "ნინო",
        "ქულა": 90
    },
    "student2": {
        "სახელი": "ლუკა",
        "ქულა": 85
    }
}

print("პირველი მოსწავლის სახელი:", school["student1"]["სახელი"])
print("მეორე მოსწავლის ქულა:", school["student2"]["ქულა"])

# 5

movie = {
    "სახელი": "Inception",
    "რეჟისორი": "Christopher Nolan",
    "წელი": 2010,
    "ჟანრები": ("Sci-Fi", "Action"),
    "მსახიობები": ["Leonardo DiCaprio", "Joseph Gordon-Levitt"]
}


print("სიგრძე:", len(movie))

director = movie.get("რეჟისორი")
print("რეჟისორი:", director)

del movie["წელი"]
print(movie)

movie.clear()
print(movie)