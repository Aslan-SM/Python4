# ==============================
# 1. analyze_number(n)
# ==============================

def analyze_number(n):
    if n % 2 == 0:
        parity = "Even"
    else:
        parity = "Odd"

    if n > 0:
        sign = "Positive"
    elif n < 0:
        sign = "Negative"
    else:
        sign = "Zero"

    square = n ** 2

    return parity, sign, square


# ==============================
# 2. find_max(*numbers)
# ==============================

def find_max(*numbers):
    if not numbers:
        return None
    return max(numbers)


# ==============================
# 3. Map + Filter + Lambda
# ==============================

nums = [5, 12, 7, 18, 20]

filtered_squared = list(
    map(lambda x: x ** 2,
        filter(lambda x: x > 10, nums))
)


# ==============================
# 4. Custom Sorting with Lambda
# ==============================

students = [("Ali", 85), ("Dina", 92), ("Mira", 78)]

sorted_students = sorted(
    students,
    key=lambda x: x[1],
    reverse=True
)


# ==============================
# 5. Movie Class
# ==============================

class Movie:
    def __init__(self, title, rating):
        self.title = title
        self.rating = rating

    def is_recommended(self):
        return self.rating >= 8

    def display_info(self):
        print("Title:", self.title)
        print("Rating:", self.rating)
        print("Recommended:", self.is_recommended())


# ==============================
# 6. Inventory Item
# ==============================

class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_value(self):
        return self.price * self.quantity

    def restock(self, amount):
        self.quantity += amount

    def sell(self, amount):
        if amount > self.quantity:
            print("Not enough quantity available.")
        else:
            self.quantity -= amount
            print(amount, self.name, "sold.")


# ==============================
# 7. Playlist Manager
# ==============================

class Song:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration


class Playlist:
    def __init__(self):
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def total_duration(self):
        return sum(song.duration for song in self.songs)

    def longest_song(self):
        return max(self.songs, key=lambda song: song.duration)

    def show_playlist(self):
        for song in self.songs:
            print(song.title, "-", song.duration, "min")

        longest = self.longest_song()
        print("Longest song:", longest.title, "-", longest.duration, "min")


# ==============================
# TESTING ALL TASKS
# ==============================

print(analyze_number(4))
print(find_max(3, 7, 2, 10))
print(filtered_squared)
print(sorted_students)

print("\n--- Movie ---")
movie1 = Movie("Inception", 9)
movie1.display_info()

print("\n--- Item ---")
item1 = Item("Laptop", 500, 3)
print("Total value:", item1.total_value())
item1.sell(2)
item1.sell(5)
item1.restock(4)
print("Quantity:", item1.quantity)

print("\n--- Playlist ---")
song1 = Song("Song A", 3)
song2 = Song("Song B", 5)
song3 = Song("Song C", 4)

playlist = Playlist()
playlist.add_song(song1)
playlist.add_song(song2)
playlist.add_song(song3)

playlist.show_playlist()
print("Total duration:", playlist.total_duration(), "min")