#!/usr/bin/env python3

from bookstore_management import Book


class Fiction(Book):
    def __init__(self, title, author, price, genre):
        super().__init__(title, author, price)
        self.genre = genre
    
    def __str__(self):
        base = super().__str__()
        return f"{base} - Genre: {self.genre}"


class NonFiction(Book):
    def __init__(self, title, author, price, subject):
        super().__init__(title, author, price)
        self.subject = subject

    def __str__(self):
        base = super().__str__()
        return f"{base} - Subject: {self.subject}"


class Textbook(Book):
    def __init__(self, title, author, price, course_name):
        super().__init__(title, author, price)
        self.course_name = course_name

    def __str__(self):
        base = super().__str__()
        return f"{base} - Course: {self.course_name}"
