"""Week 3 Q1: Python classes + MySQL. Requires the supplied setup.sql schema."""
import hashlib
import secrets
from datetime import date
from decimal import Decimal
from getpass import getpass
import mysql.connector


# Small password helpers. They only protect/verify saved login passwords.
def make_password(password):
    if not password:
        raise ValueError("Password cannot be empty.")
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 300000)
    return salt + ":" + digest.hex()


def password_matches(password, saved):
    try:
        salt, expected = saved.split(":")
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 300000)
        return secrets.compare_digest(actual.hex(), expected)
    except (ValueError, TypeError):
        return False


class Book:
    def __init__(self, book_id, title, author, price, publisher):
        price = Decimal(str(price))
        if book_id <= 0 or not title.strip() or not author.strip():
            raise ValueError("Positive ID, title and author are required.")
        if not price.is_finite() or price < 0:
            raise ValueError("Price must be a finite nonnegative number.")
        self.book_id, self.title, self.author = book_id, title.strip(), author.strip()
        self.price, self.publisher = price, publisher.strip()


class DataBase:
    def __init__(self, password, username="root"):
        self.connection = mysql.connector.connect(
            host="127.0.0.1", port=3306, user=username, password=password,
            database="library_management", autocommit=True
        )
        self.cursor = self.connection.cursor(buffered=True)

    def query(self, sql, values=()):
        self.cursor.execute(sql, values)
        return self.cursor.fetchall()

    def require_role(self, user_id, role):
        rows = self.query("SELECT role FROM Users WHERE id=%s", (user_id,))
        if not rows or rows[0][0] != role:
            raise ValueError("Account does not have permission for this action.")

    def add_user(self, user_id, password, role, actor=None):
        if not user_id.strip() or len(user_id.strip()) > 20 or role not in ("librarian", "student"):
            raise ValueError("Valid ID (up to 20 characters) and role required.")
        saved = make_password(password)
        self.connection.start_transaction()
        try:
            if actor is None:
                if self.query("SELECT id FROM Users") or role != "librarian":
                    raise ValueError("Initial setup is only allowed for an empty Users table.")
            else:
                self.require_role(actor, "librarian")
            self.cursor.execute("INSERT INTO Users (id,password_hash,role) VALUES (%s,%s,%s)",
                                (user_id.strip(), saved, role))
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise

    def login(self, user_id, password):
        rows = self.query("SELECT password_hash,role FROM Users WHERE id=%s", (user_id,))
        if not rows or not password_matches(password, rows[0][0]):
            raise ValueError("Incorrect user ID or password.")
        return Librarian(user_id, self) if rows[0][1] == "librarian" else Student(user_id, self)

    def add_book(self, actor, book):
        self.require_role(actor, "librarian")
        self.connection.start_transaction()
        try:
            existing = self.query("SELECT title,author,price,publisher FROM Books WHERE id=%s FOR UPDATE", (book.book_id,))
            details = (book.title, book.author, book.price, book.publisher)
            if existing:
                if existing[0] != details:
                    raise ValueError("ID belongs to a book with different details. Use the saved details to add another copy.")
                self.cursor.execute("UPDATE Inventory SET count=count+1 WHERE book_id=%s", (book.book_id,))
                if self.cursor.rowcount != 1:
                    raise ValueError("Inventory row missing; no changes saved.")
            else:
                self.cursor.execute("INSERT INTO Books VALUES (%s,%s,%s,%s,%s)", (book.book_id, *details))
                self.cursor.execute("INSERT INTO Inventory VALUES (%s,1)", (book.book_id,))
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise

    def delete_book(self, actor, book_id):
        self.require_role(actor, "librarian")
        self.connection.start_transaction()
        try:
            if not self.query("SELECT id FROM Books WHERE id=%s FOR UPDATE", (book_id,)):
                raise ValueError("Unknown book ID.")
            if self.query("SELECT book_id FROM IssuedBooks WHERE book_id=%s", (book_id,)):
                raise ValueError("Return issued copies before deleting this title.")
            self.cursor.execute("DELETE FROM Inventory WHERE book_id=%s", (book_id,))
            self.cursor.execute("DELETE FROM Books WHERE id=%s", (book_id,))
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise

    def delete_user(self, actor, user_id):
        self.require_role(actor, "librarian")
        if actor == user_id:
            raise ValueError("Cannot delete your own logged-in account.")
        self.connection.start_transaction()
        try:
            if not self.query("SELECT id FROM Users WHERE id=%s FOR UPDATE", (user_id,)):
                raise ValueError("Unknown user ID.")
            if self.query("SELECT book_id FROM IssuedBooks WHERE user_id=%s", (user_id,)):
                raise ValueError("User must return all borrowed books first.")
            self.cursor.execute("DELETE FROM Users WHERE id=%s", (user_id,))
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise

    def borrow_book(self, user_id, book_id):
        self.connection.start_transaction()
        try:
            # Serialize requests from this student before checking the 3-book limit.
            rows = self.query("SELECT role FROM Users WHERE id=%s FOR UPDATE", (user_id,))
            if not rows or rows[0][0] != "student":
                raise ValueError("A student account is required.")
            if self.query("SELECT COUNT(*) FROM IssuedBooks WHERE user_id=%s", (user_id,))[0][0] >= 3:
                raise ValueError("Maximum three books at once.")
            if not self.query("SELECT id FROM Books WHERE id=%s FOR UPDATE", (book_id,)):
                raise ValueError("Unknown book ID.")
            if self.query("SELECT book_id FROM IssuedBooks WHERE user_id=%s AND book_id=%s", (user_id,book_id)):
                raise ValueError("You already borrowed this title.")
            self.cursor.execute("UPDATE Inventory SET count=count-1 WHERE book_id=%s AND count>0", (book_id,))
            if self.cursor.rowcount != 1:
                raise ValueError("No copies available.")
            self.cursor.execute("INSERT INTO IssuedBooks VALUES (%s,%s,%s)", (book_id,user_id,date.today()))
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise

    def return_book(self, user_id, book_id):
        self.connection.start_transaction()
        try:
            rows = self.query("SELECT role FROM Users WHERE id=%s FOR UPDATE", (user_id,))
            if not rows or rows[0][0] != "student":
                raise ValueError("A student account is required.")
            self.query("SELECT id FROM Books WHERE id=%s FOR UPDATE", (book_id,))
            self.cursor.execute("DELETE FROM IssuedBooks WHERE book_id=%s AND user_id=%s", (book_id,user_id))
            if self.cursor.rowcount != 1:
                raise ValueError("You have not borrowed this book.")
            self.cursor.execute("UPDATE Inventory SET count=count+1 WHERE book_id=%s", (book_id,))
            if self.cursor.rowcount != 1:
                raise ValueError("Inventory row missing; return cancelled.")
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise

    def inventory(self, available_only=False):
        sql = "SELECT b.id,b.title,i.count FROM Books b JOIN Inventory i ON b.id=i.book_id"
        if available_only:
            sql += " WHERE i.count>0"
        return self.query(sql + " ORDER BY b.id")

    def close(self):
        self.cursor.close()
        self.connection.close()


class User:
    def __init__(self, user_id, database):
        self.user_id, self.database = user_id, database

    def book_info(self, book_id):
        return self.database.query("SELECT * FROM Books WHERE id=%s", (book_id,))


class Librarian(User):
    def add_book(self, book):
        self.database.add_book(self.user_id, book)

    def delete_book(self, book_id):
        self.database.delete_book(self.user_id, book_id)

    def check_inventory(self):
        return self.database.inventory()

    def issued_books(self):
        self.database.require_role(self.user_id, "librarian")
        return self.database.query("""SELECT b.id,b.title,u.id,ib.issued_date FROM IssuedBooks ib
            JOIN Books b ON b.id=ib.book_id JOIN Users u ON u.id=ib.user_id ORDER BY u.id,b.id""")

    def add_user(self, user_id, password, role):
        self.database.add_user(user_id,password,role,self.user_id)

    def delete_user(self, user_id):
        self.database.delete_user(self.user_id,user_id)


class Student(User):
    def borrow_book(self, book_id):
        self.database.borrow_book(self.user_id,book_id)

    def return_book(self, book_id):
        self.database.return_book(self.user_id,book_id)

    def available_books(self):
        return self.database.inventory(available_only=True)

    def my_books(self):
        return self.database.query("SELECT book_id,issued_date FROM IssuedBooks WHERE user_id=%s", (self.user_id,))


def show(rows):
    if not rows:
        print("No matching records.")
    for row in rows:
        print(" | ".join(str(item) for item in row))


def menu(user):
    while True:
        if isinstance(user,Librarian):
            print("\n1 Add book/copy | 2 Delete title | 3 Inventory | 4 Issued books"
                  "\n5 Add user | 6 Delete user | 7 Book info | 0 Logout")
        else:
            print("\n1 Available books | 2 Book info | 3 Borrow | 4 Return | 5 My books | 0 Logout")
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        try:
            if isinstance(user,Librarian):
                if choice == "1":
                    book_id = int(input("Book ID: "))
                    rows = user.book_info(book_id)
                    if rows:
                        user.add_book(Book(*rows[0]))
                    else:
                        user.add_book(Book(book_id,input("Title: "),input("Author: "),
                                           input("Price: "),input("Publisher: ")))
                    print("Added one copy.")
                elif choice == "2":
                    book_id = int(input("Book ID: "))
                    if input("Delete ENTIRE title and all available copies? Type YES: ") == "YES":
                        user.delete_book(book_id)
                        print("Title deleted.")
                elif choice == "3": show(user.check_inventory())
                elif choice == "4": show(user.issued_books())
                elif choice == "5":
                    user_id = input("New user ID: ").strip()
                    role = input("Role (student/librarian): ").strip().lower()
                    user.add_user(user_id,getpass("New user's password: "),role)
                    print("User created.")
                elif choice == "6":
                    user.delete_user(input("User ID to delete: ").strip())
                    print("User deleted.")
                elif choice == "7": show(user.book_info(int(input("Book ID: "))))
                else: print("Invalid choice.")
            else:
                if choice == "1": show(user.available_books())
                elif choice == "2": show(user.book_info(int(input("Book ID: "))))
                elif choice == "3":
                    user.borrow_book(int(input("Book ID: ")))
                    print("Borrowed.")
                elif choice == "4":
                    user.return_book(int(input("Book ID: ")))
                    print("Returned.")
                elif choice == "5": show(user.my_books())
                else: print("Invalid choice.")
        except (ValueError,ArithmeticError,mysql.connector.Error) as error:
            print("Action failed:",error)


def main():
    database = None
    try:
        print("Connect to MySQL (these credentials are separate from library login).")
        username = input("MySQL username [root]: ").strip() or "root"
        database = DataBase(getpass("MySQL password: "),username)
        while not database.query("SELECT id FROM Users"):
            print("First run: create the initial LIBRARIAN account.")
            user_id = input("New librarian ID: ").strip()
            try:
                database.add_user(user_id,getpass("New librarian password: "),"librarian")
            except (ValueError,mysql.connector.Error) as error:
                print("Setup failed:",error)
        while True:
            choice = input("\n1 Login | 0 Exit: ").strip()
            if choice == "0": break
            if choice != "1": continue
            try:
                user = database.login(input("Library user ID: ").strip(),getpass("Library password: "))
                print("Welcome,",user.user_id)
                menu(user)
            except (ValueError,mysql.connector.Error) as error:
                print("Login failed:",error)
    except (mysql.connector.Error,KeyboardInterrupt,EOFError) as error:
        print("Stopped:",error)
    finally:
        if database is not None: database.close()


if __name__ == "__main__":
    main()
