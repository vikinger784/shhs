#!/usr/bin/env python3

import json
import os
import sys

class Book:
    def __init__(self, title: str, author: str, price: float):
        self.title = title
        self.author = author
        self.price = price

    def __str__(self) -> str:
        return f"{self.title} by {self.author} - ${self.price:.2f}"

    def to_dict(self) -> dict:
        return {
            "type": self.__class__.__name__,
            "title": self.title,
            "author": self.author,
            "price": self.price
        }

def save_book_data(book_obj: Book) -> None:
    filename = f"{book_obj.title}_{book_obj.author}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(book_obj.to_dict(), f, ensure_ascii=False, indent=4)

def load_book_data(title: str, author: str) -> Book:
    from bookstore_models import Fiction, NonFiction, Textbook

    filename = f"{title}_{author}.json"
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    btype = data.get("type", "Book")
    if btype == "Fiction":
        return Fiction(data["title"], data["author"], data["price"], data.get("genre"))
    elif btype == "NonFiction":
        return NonFiction(data["title"], data["author"], data["price"], data.get("subject"))
    elif btype == "Textbook":
        course = data.get("course") or data.get("course_name")
        return Textbook(data["title"], data["author"], data["price"], course)
    else:
        return Book(data["title"], data["author"], data["price"])

def create_book(
    book_type: str,
    title: str,
    author: str,
    price: float,
    unique_attribute: str | None = None
) -> Book:
    from bookstore_models import Fiction, NonFiction, Textbook

    if book_type == "Fiction":
        return Fiction(title, author, price, unique_attribute)
    elif book_type == "NonFiction":
        return NonFiction(title, author, price, unique_attribute)
    elif book_type == "Textbook":
        return Textbook(title, author, price, unique_attribute)
    else:
        return Book(title, author, price)

def print_usage() -> None:
    print("Usage:")
    print("  python bookstore_management.py create <Type> <Title> <Author> <Price> [UniqueAttribute]")
    print("  python bookstore_management.py load   <Title> <Author>")

def main(args: list[str]) -> None:
    cmd = args[0]

    if cmd == "create":
        if len(args) < 5:
            print_usage()
            sys.exit(1)
        _, btype, title, author, price_str, *extras = args
        price = float(price_str)
        uniq = extras[0] if extras else None

        book = create_book(btype, title, author, price, uniq)
        print(book)
        save_book_data(book)

    elif cmd == "load":
        if len(args) < 3:
            print_usage()
            sys.exit(1)
        _, title, author = args
        book = load_book_data(title, author)
        print(book)

    else:
        print("Invalid command.")
        print_usage()
        sys.exit(1)

if __name__ == "__main__":
    args = sys.argv

# Casos de prueba:
    if len(args) == 1:
        print("=== Case 1: Textbook (Anatomy for Medicine) ===")
        tb = create_book("Textbook", "Anatomy for Medicine", "Tortora", 120.00, "Medicine")
        print("Created:", tb)
        save_book_data(tb)
        print("Loaded :", load_book_data("Anatomy for Medicine", "Tortora"))
        os.remove("Anatomy for Medicine_Tortora.json")
        print()

        print("=== Case 2: Fiction (Foundation) ===")
        fic = create_book("Fiction", "Foundation", "Isaac Asimov", 15.00, "Science Fiction")
        print("Created:", fic)
        save_book_data(fic)
        print("Loaded :", load_book_data("Foundation", "Isaac Asimov"))
        os.remove("Foundation_Isaac Asimov.json")
        print()

        print("=== Case 3: Fiction (The Shining) ===")
        sk = create_book("Fiction", "The Shining", "Stephen King", 9.50, "Horror")
        print("Created:", sk)
        save_book_data(sk)
        print("Loaded :", load_book_data("The Shining", "Stephen King"))
        os.remove("The Shining_Stephen King.json")
        print()
    else:
        main(args[1:])
