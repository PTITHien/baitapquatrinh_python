from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []


    def add_book(self):
        try:
            book_id = input("Book ID: ").strip().upper()
            for book in self.books:
                if book.id == book_id:
                    print("Book ID already exists!")
                    return

            title = input("Title: ").strip()
            author = input("Author: ").strip()

            quantity = int(input("Quantity: "))
            if quantity < 0:
                raise ValueError
            book = Book(
                book_id,
                title,
                author,
                quantity
            )
            self.books.append(book)
            print("Added successfully!")
        except ValueError:
            print("Invalid quantity!")


    def view_books(self):
        if not self.books:
            print("No books found!")
            return
        for book in self.books:
            book.show_info()


    def search_book(self):
        book_id = input("Enter book ID: ")
        for book in self.books:
            if book.id == book_id:
                print("Book found:")
                book.show_info()
                return
        print("Book not found!")


    def delete_book(self):
        book_id = input("Enter book ID: ")
        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                print("Deleted successfully!")
                return
        print("Book not found!")


    def add_student(self):
        student_id = input("Student ID: ")
        for student in self.students:
            if student.id == student_id:
                print("Student ID already exists!")
                return
        name = input("Name: ")
        class_name = input("Class: ")
        student = Student(
            student_id,
            name,
            class_name
        )
        self.students.append(student)
        print("Added successfully!")


    def view_students(self):
        if not self.students:
            print("No students found!")
            return
        for student in self.students:
            student.show_info()


    def search_student(self):
        student_id = input("Enter student ID: ")
        for student in self.students:
            if student.id == student_id:
                print("Student found:")
                student.show_info()
                return
        print("Student not found!")


    def delete_student(self):
        student_id = input("Enter student ID: ")
        for student in self.students:
            if student.id == student_id:
                self.students.remove(student)
                print("Deleted successfully!")
                return
        print("Student not found!")


    def borrow_book(self):
        student_id = input("Student ID: ")
        book_id = input("Book ID: ")
        student = None
        book = None
        for s in self.students:
            if s.id == student_id:
                student = s
                break
        if student is None:
            print("Student not found!")
            return
        for b in self.books:
            if b.id == book_id:
                book = b
                break
        if book is None:
            print("Book not found!")
            return
        if book.borrow():
            print("Borrow successful!")
        else:
            print("Book out of stock!")


    def return_book(self):
        book_id = input("Book ID: ")
        for book in self.books:
            if book.id == book_id:
                book.return_book()
                print("Return successful!")
                return
        print("Book not found!")
