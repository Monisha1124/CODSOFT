# Simple Recommendation System

movies = {
    "action": ["KGF", "Vikram", "Leo"],
    "romance": ["Titanic", "96", "Love Today"],
    "comedy": ["Doctor", "Jailer", "Boss Engira Bhaskaran"],
    "thriller": ["Ratsasan", "Drishyam", "Anjaam Pathiraa"]
}

print("🎬 Movie Recommendation System")
print("Available genres: action, romance, comedy, thriller")

user = input("Enter your favorite genre: ").lower()

if user in movies:
    print("Recommended movies for you:")
    for movie in movies[user]:
        print("👉", movie)
else:
    print("❌ Sorry, genre not found")