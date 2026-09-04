class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        
    def __str__(self):
        return f"{self.title} – {self.author} ({self.year})"
    
    
book_1 = Book("7 nawyków skutecznego działania", "Stephen R. Covey", 1989)
book_2 = Book("Start with Why", "Simon Sinek", 2011)
book_3 = Book("Continuous Delivery", "Jez Humble, David Farley", 2010)

print(book_1)
print(book_2)
print(book_3)