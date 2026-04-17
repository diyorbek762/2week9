from dataclasses import dataclass
@dataclass
class Book:
    title: str
    author: str
    pages: int

b1 = Book("Men", "No one", 219)
b2 = Book("Men", "No one", 219)
print(b1)

print(b1==b2)