from dataclasses import dataclass,field

@dataclass
class Book:
      book_id : str
      title : str
    
      borrowed_by :str | None = None
@dataclass    
class Student:
      student_id : str
      name : str
@dataclass  
class Library :
      books: dict[str, Book] = field(default_factory=dict)
      students: dict[str, Student] = field(default_factory=dict)      
    
      def add_student(self, student_id, name):
          if student_id in self.students:
             raise ValueError("already exists")
         
          new_student = Student(student_id, name)
          
          self.students[student_id] = new_student
        
      def get_book(self, book_id):
          book = self.books.get(book_id)

          if book is None:
            raise ValueError("Unknown book ID.")

          return book
         
          
          
      def add_book(self, book_id, title):
          if book_id in self.books:
             raise ValueError("already exists")

          new_book = Book(book_id, title)
          
          self.books[book_id]=new_book


      def available_books(self) :
          available = []
 
          for book in self.books.values():
              if book.borrowed_by is None:
                 available.append(book)

          return available

      def lend(self,book_id , student_id):
          if student_id not in self.students:
             raise ValueError("doesnt exist bro")
          book = self.get_book(book_id)
    
          if book.borrowed_by is not None:
             raise ValueError("This book is already on loan.")

      def recieve(self, book_id, student_id):
          book = self.get_book(book_id)

          if book.borrowed_by is None:
            raise ValueError("This book is already available.")

          if book.borrowed_by != student_id:
            raise ValueError("This book was borrowed by a different student.")

          book.borrowed_by = None
      def delete_book(self , book_id ):
          book = self.get_book(book_id)

          if book.borrowed_by is not None:
            raise ValueError("Return the book before deleting it.")

          del self.books[book_id]
      
      def save_library(library):
          book_records = []

          for book in library.books.values():
              book_records.append((book.book_id, book.title, book.borrowed_by))

          student_records = []

          for student in library.students.values():
              student_records.append((student.student_id, student.name))

      data = {
        "books": book_records,
        "students": student_records,
    }
      
      
      
      
      
      
      
library = Library()
library.add_student("S01", "Pulkit")
library.add_book("B101", "Python Basics")
library.add_book("B102", "Data Structures")

print(library.students["S01"].name)
print(library.books["B101"].title)
