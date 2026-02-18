import mysql.connector
from datetime import date

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="library_db"
)

cursor = conn.cursor()


# -------------------------
# Add Book
# -------------------------
def add_book(title, author, quantity):
    sql = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"
    values = (title, author, quantity)
    cursor.execute(sql, values)
    conn.commit()
    print("Book added successfully!")


# -------------------------
# Update Book
# -------------------------
def update_book(book_id, quantity):
    sql = "UPDATE books SET quantity=%s WHERE book_id=%s"
    values = (quantity, book_id)
    cursor.execute(sql, values)
    conn.commit()
    print("Book updated successfully!")


# -------------------------
# Delete Book
# -------------------------
def delete_book(book_id):
    sql = "DELETE FROM books WHERE book_id=%s"
    cursor.execute(sql, (book_id,))
    conn.commit()
    print("Book deleted successfully!")


# -------------------------
# Register User
# -------------------------
def register_user(name, email):
    sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
    cursor.execute(sql, (name, email))
    conn.commit()
    print("User registered successfully!")


# -------------------------
# Issue Book
# -------------------------
def issue_book(book_id, user_id):
    cursor.execute("SELECT quantity FROM books WHERE book_id=%s", (book_id,))
    result = cursor.fetchone()

    if result and result[0] > 0:
        cursor.execute(
            "INSERT INTO issued_books (book_id, user_id, issue_date) VALUES (%s, %s, %s)",
            (book_id, user_id, date.today())
        )
        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE book_id=%s",
            (book_id,)
        )
        conn.commit()
        print("Book issued successfully!")
    else:
        print("Book not available!")


# -------------------------
# Return Book
# -------------------------
def return_book(book_id, user_id):
    cursor.execute("""
        UPDATE issued_books
        SET return_date=%s
        WHERE book_id=%s AND user_id=%s AND return_date IS NULL
    """, (date.today(), book_id, user_id))

    cursor.execute(
        "UPDATE books SET quantity = quantity + 1 WHERE book_id=%s",
        (book_id,)
    )
    conn.commit()
    print("Book returned successfully!")


# -------------------------
# View Issued Books
# -------------------------
def view_issued_books():
    cursor.execute("""
        SELECT issue_id, book_id, user_id, issue_date
        FROM issued_books
        WHERE return_date IS NULL
    """)

    records = cursor.fetchall()
    for row in records:
        print(row)


# -------------------------
# Menu System
# -------------------------
while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Update Book Quantity")
    print("3. Delete Book")
    print("4. Register User")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. View Issued Books")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        title = input("Title: ")
        author = input("Author: ")
        quantity = int(input("Quantity: "))
        add_book(title, author, quantity)

    elif choice == 2:
        book_id = int(input("Book ID: "))
        quantity = int(input("New Quantity: "))
        update_book(book_id, quantity)

    elif choice == 3:
        book_id = int(input("Book ID: "))
        delete_book(book_id)

    elif choice == 4:
        name = input("Name: ")
        email = input("Email: ")
        register_user(name, email)

    elif choice == 5:
        book_id = int(input("Book ID: "))
        user_id = int(input("User ID: "))
        issue_book(book_id, user_id)

    elif choice == 6:
        book_id = int(input("Book ID: "))
        user_id = int(input("User ID: "))
        return_book(book_id, user_id)

    elif choice == 7:
        view_issued_books()

    elif choice == 8:
        break

conn.close()
