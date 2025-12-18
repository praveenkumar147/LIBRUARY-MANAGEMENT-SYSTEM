import sqlite3
import pandas as pd
from datetime import datetime
import sys

class LibraryManagementSystem:
    def __init__(self, db_name='D:\\vicky\\img\\library.db'):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()
        
    def create_tables(self):
        # Create books table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            isbn TEXT PRIMARY KEY,
            book_title TEXT,
            category TEXT,
            rental_price REAL,
            status TEXT,
            author TEXT,
            publisher TEXT
        )
        ''')
        
        # Create members table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS members (
            member_id TEXT PRIMARY KEY,
            member_name TEXT,
            member_address TEXT,
            reg_date TEXT
        )
        ''')
        
        # Create employees table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            emp_id TEXT PRIMARY KEY,
            emp_name TEXT,
            position TEXT,
            salary REAL,
            branch_id TEXT
        )
        ''')
        
        # Create branches table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS branches (
            branch_id TEXT PRIMARY KEY,
            manager_id TEXT,
            branch_address TEXT,
            contact_no TEXT
        )
        ''')
        
        # Create issued_books table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS issued_books (
            issued_id TEXT PRIMARY KEY,
            member_id TEXT,
            book_title TEXT,
            issued_date TEXT,
            book_isbn TEXT,
            emp_id TEXT,
            FOREIGN KEY (member_id) REFERENCES members(member_id),
            FOREIGN KEY (book_isbn) REFERENCES books(isbn),
            FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
        )
        ''')
        
        # Create returned_books table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS returned_books (
            return_id TEXT PRIMARY KEY,
            issued_id TEXT,
            return_date TEXT,
            return_book_name TEXT,
            return_book_isbn TEXT,
            FOREIGN KEY (issued_id) REFERENCES issued_books(issued_id)
        )
        ''')
        
        self.conn.commit()
    
    def insert_sample_data(self):
        # Insert sample books
        books_data = [
            ('978-0-553-21311-0', 'The Catcher in the Rye', 'Classic', 7.0, 'yes', 'J.D. Salinger', 'Little, Brown and Company'),
            ('978-0-330-25864-9', 'Animal Farm', 'Classic', 5.5, 'yes', 'George Orwell', 'Penguin Books'),
            ('978-0-14-118270-1', 'One Hundred Years of Solitude', 'Fiction', 8.0, 'yes', 'Gabriel Garcia Marquez', 'Penguin Books'),
            ('978-0-595-67613-4', 'The Great Gatsby', 'Classic', 6.5, 'yes', 'F. Scott Fitzgerald', 'Scribner')
        ]
        
        self.cursor.executemany('''
        INSERT OR IGNORE INTO books (isbn, book_title, category, rental_price, status, author, publisher)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', books_data)
        
        # Insert sample members
        members_data = [
            ('C101', 'Alice Johnson', '123 Main St', '15-05-2021'),
            ('C102', 'Bob Smith', '456 Elm St', '20-06-2021'),
            ('C106', 'Member C106', 'Address C106', '01-01-2023'),
            ('C107', 'Member C107', 'Address C107', '01-01-2023'),
            ('C108', 'Member C108', 'Address C108', '01-01-2023')
        ]
        
        self.cursor.executemany('''
        INSERT OR IGNORE INTO members (member_id, member_name, member_address, reg_date)
        VALUES (?, ?, ?, ?)
        ''', members_data)
        
        # Insert sample employees
        employees_data = [
            ('E101', 'John Doe', 'Clerk', 60000, 'B001'),
            ('E104', 'Employee 104', 'Librarian', 55000, 'B001'),
            ('E109', 'Manager E109', 'Manager', 75000, 'B001'),
            ('E100', 'Manager E100', 'Manager', 80000, 'B003')
        ]
        
        self.cursor.executemany('''
        INSERT OR IGNORE INTO employees (emp_id, emp_name, position, salary, branch_id)
        VALUES (?, ?, ?, ?, ?)
        ''', employees_data)
        
        # Insert sample branches
        branches_data = [
            ('B001', 'E109', '123 Main St', '919000000000'),
            ('B002', 'E109', '456 Elm St', '919000000001'),
            ('B003', 'E100', '700 Gold St', '919000000002')
        ]
        
        self.cursor.executemany('''
        INSERT OR IGNORE INTO branches (branch_id, manager_id, branch_address, contact_no)
        VALUES (?, ?, ?, ?)
        ''', branches_data)
        
        # Insert sample issued books
        issued_data = [
            ('IS106', 'C106', 'Animal Farm', '10-03-2024', '978-0-330-25864-9', 'E104'),
            ('IS107', 'C107', 'One Hundred Years of Solitude', '11-03-2024', '978-0-14-118270-1', 'E104'),
            ('IS108', 'C108', 'The Great Gatsby', '12-03-2024', '978-0-595-67613-4', 'E104')
        ]
        
        self.cursor.executemany('''
        INSERT OR IGNORE INTO issued_books (issued_id, member_id, book_title, issued_date, book_isbn, emp_id)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', issued_data)
        
        # Insert sample returned books
        returned_data = [
            ('RS101', 'IS101', '06-06-2023', None, None),
            ('RS102', 'IS105', '07-06-2023', None, None)
        ]
        
        self.cursor.executemany('''
        INSERT OR IGNORE INTO returned_books (return_id, issued_id, return_date, return_book_name, return_book_isbn)
        VALUES (?, ?, ?, ?, ?)
        ''', returned_data)
        
        self.conn.commit()
        print("Sample data inserted successfully!")
    
    def add_book(self):
        print("\n=== Add New Book ===")
        isbn = input("Enter ISBN: ")
        title = input("Enter Book Title: ")
        category = input("Enter Category: ")
        rental_price = float(input("Enter Rental Price: "))
        author = input("Enter Author: ")
        publisher = input("Enter Publisher: ")
        
        self.cursor.execute('''
        INSERT INTO books (isbn, book_title, category, rental_price, status, author, publisher)
        VALUES (?, ?, ?, ?, 'yes', ?, ?)
        ''', (isbn, title, category, rental_price, author, publisher))
        
        self.conn.commit()
        print("Book added successfully!")
    
    def add_member(self):
        print("\n=== Add New Member ===")
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")
        address = input("Enter Address: ")
        reg_date = datetime.now().strftime("%d-%m-%Y")
        
        self.cursor.execute('''
        INSERT INTO members (member_id, member_name, member_address, reg_date)
        VALUES (?, ?, ?, ?)
        ''', (member_id, name, address, reg_date))
        
        self.conn.commit()
        print("Member added successfully!")
    
    def issue_book(self):
        print("\n=== Issue Book ===")
        
        # Show available books
        print("\nAvailable Books:")
        self.cursor.execute("SELECT isbn, book_title, author FROM books WHERE status = 'yes'")
        available_books = self.cursor.fetchall()
        
        for book in available_books:
            print(f"ISBN: {book[0]}, Title: {book[1]}, Author: {book[2]}")
        
        issued_id = input("\nEnter Issue ID: ")
        member_id = input("Enter Member ID: ")
        book_isbn = input("Enter Book ISBN: ")
        emp_id = input("Enter Employee ID: ")
        
        # Get book details
        self.cursor.execute("SELECT book_title FROM books WHERE isbn = ?", (book_isbn,))
        book = self.cursor.fetchone()
        
        if book:
            book_title = book[0]
            issue_date = datetime.now().strftime("%d-%m-%Y")
            
            # Update book status to 'no' (issued)
            self.cursor.execute("UPDATE books SET status = 'no' WHERE isbn = ?", (book_isbn,))
            
            # Insert into issued_books
            self.cursor.execute('''
            INSERT INTO issued_books (issued_id, member_id, book_title, issued_date, book_isbn, emp_id)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (issued_id, member_id, book_title, issue_date, book_isbn, emp_id))
            
            self.conn.commit()
            print(f"Book '{book_title}' issued successfully to member {member_id}")
        else:
            print("Book not found!")
    
    def return_book(self):
        print("\n=== Return Book ===")
        
        # Show issued books
        print("\nIssued Books:")
        self.cursor.execute('''
        SELECT ib.issued_id, ib.member_id, ib.book_title, ib.issued_date, m.member_name
        FROM issued_books ib
        JOIN members m ON ib.member_id = m.member_id
        ''')
        
        issued_books = self.cursor.fetchall()
        for book in issued_books:
            print(f"Issue ID: {book[0]}, Member: {book[4]}, Book: {book[2]}, Issued: {book[3]}")
        
        return_id = input("\nEnter Return ID: ")
        issued_id = input("Enter Issue ID to return: ")
        
        # Get book details
        self.cursor.execute("SELECT book_isbn FROM issued_books WHERE issued_id = ?", (issued_id,))
        result = self.cursor.fetchone()
        
        if result:
            book_isbn = result[0]
            return_date = datetime.now().strftime("%d-%m-%Y")
            
            # Update book status back to 'yes' (available)
            self.cursor.execute("UPDATE books SET status = 'yes' WHERE isbn = ?", (book_isbn,))
            
            # Insert into returned_books
            self.cursor.execute('''
            INSERT INTO returned_books (return_id, issued_id, return_date, return_book_name, return_book_isbn)
            VALUES (?, ?, ?, NULL, NULL)
            ''', (return_id, issued_id, return_date))
            
            self.conn.commit()
            print("Book returned successfully!")
        else:
            print("Issue ID not found!")
    
    def search_books(self):
        print("\n=== Search Books ===")
        print("1. Search by Title")
        print("2. Search by Author")
        print("3. Search by Category")
        print("4. Search by ISBN")
        
        choice = input("\nEnter your choice (1-4): ")
        search_term = input("Enter search term: ")
        
        if choice == '1':
            self.cursor.execute("SELECT * FROM books WHERE book_title LIKE ?", ('%' + search_term + '%',))
        elif choice == '2':
            self.cursor.execute("SELECT * FROM books WHERE author LIKE ?", ('%' + search_term + '%',))
        elif choice == '3':
            self.cursor.execute("SELECT * FROM books WHERE category LIKE ?", ('%' + search_term + '%',))
        elif choice == '4':
            self.cursor.execute("SELECT * FROM books WHERE isbn = ?", (search_term,))
        else:
            print("Invalid choice!")
            return
        
        books = self.cursor.fetchall()
        
        if books:
            print("\nSearch Results:")
            print("-" * 80)
            for book in books:
                print(f"ISBN: {book[0]}")
                print(f"Title: {book[1]}")
                print(f"Category: {book[2]}")
                print(f"Rental Price: ${book[3]}")
                print(f"Available: {'Yes' if book[4] == 'yes' else 'No'}")
                print(f"Author: {book[5]}")
                print(f"Publisher: {book[6]}")
                print("-" * 80)
        else:
            print("No books found!")
    
    def generate_report(self):
        print("\n=== Generate Report ===")
        print("1. Books Report")
        print("2. Members Report")
        print("3. Issued Books Report")
        print("4. Returned Books Report")
        print("5. Financial Report (Rental Income)")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            self.cursor.execute("SELECT * FROM books")
            data = self.cursor.fetchall()
            df = pd.DataFrame(data, columns=['ISBN', 'Title', 'Category', 'Rental Price', 'Status', 'Author', 'Publisher'])
            print("\nBooks Report:")
            print(df.to_string(index=False))
            
        elif choice == '2':
            self.cursor.execute("SELECT * FROM members")
            data = self.cursor.fetchall()
            df = pd.DataFrame(data, columns=['Member ID', 'Name', 'Address', 'Registration Date'])
            print("\nMembers Report:")
            print(df.to_string(index=False))
            
        elif choice == '3':
            self.cursor.execute('''
            SELECT ib.issued_id, m.member_name, ib.book_title, ib.issued_date, e.emp_name
            FROM issued_books ib
            JOIN members m ON ib.member_id = m.member_id
            JOIN employees e ON ib.emp_id = e.emp_id
            ''')
            data = self.cursor.fetchall()
            df = pd.DataFrame(data, columns=['Issue ID', 'Member', 'Book', 'Issue Date', 'Issued By'])
            print("\nIssued Books Report:")
            print(df.to_string(index=False))
            
        elif choice == '4':
            self.cursor.execute("SELECT * FROM returned_books")
            data = self.cursor.fetchall()
            df = pd.DataFrame(data, columns=['Return ID', 'Issue ID', 'Return Date', 'Book Name', 'Book ISBN'])
            print("\nReturned Books Report:")
            print(df.to_string(index=False))
            
        elif choice == '5':
            # Calculate estimated rental income from all issued books
            self.cursor.execute('''
            SELECT b.book_title, b.rental_price, ib.issued_date
            FROM issued_books ib
            JOIN books b ON ib.book_isbn = b.isbn
            ''')
            data = self.cursor.fetchall()
            
            if data:
                total_income = sum(book[1] for book in data)
                df = pd.DataFrame(data, columns=['Book', 'Rental Price', 'Issue Date'])
                print("\nFinancial Report:")
                print(df.to_string(index=False))
                print(f"\nTotal Estimated Rental Income: ${total_income:.2f}")
            else:
                print("No issued books found!")
        else:
            print("Invalid choice!")
    
    def display_menu(self):
        print("\n" + "=" * 50)
        print("LIBRARY MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1. Add New Book")
        print("2. Add New Member")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. Generate Reports")
        print("7. View All Books")
        print("8. View All Members")
        print("9. View All Employees")
        print("10. View All Branches")
        print("11. View Issued Books")
        print("12. View Returned Books")
        print("13. Insert Sample Data")
        print("14. Exit")
        print("=" * 50)
    
    def run(self):
        print("Library Management System Initialized!")
        print("Database created with all necessary tables.")
        
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-14): ")
            
            if choice == '1':
                self.add_book()
            elif choice == '2':
                self.add_member()
            elif choice == '3':
                self.issue_book()
            elif choice == '4':
                self.return_book()
            elif choice == '5':
                self.search_books()
            elif choice == '6':
                self.generate_report()
            elif choice == '7':
                self.cursor.execute("SELECT * FROM books")
                books = self.cursor.fetchall()
                for book in books:
                    print(f"ISBN: {book[0]}, Title: {book[1]}, Status: {book[4]}")
            elif choice == '8':
                self.cursor.execute("SELECT * FROM members")
                members = self.cursor.fetchall()
                for member in members:
                    print(f"ID: {member[0]}, Name: {member[1]}, Address: {member[2]}")
            elif choice == '9':
                self.cursor.execute("SELECT * FROM employees")
                employees = self.cursor.fetchall()
                for emp in employees:
                    print(f"ID: {emp[0]}, Name: {emp[1]}, Position: {emp[2]}, Salary: {emp[3]}")
            elif choice == '10':
                self.cursor.execute("SELECT * FROM branches")
                branches = self.cursor.fetchall()
                for branch in branches:
                    print(f"ID: {branch[0]}, Manager: {branch[1]}, Address: {branch[2]}")
            elif choice == '11':
                self.cursor.execute("SELECT * FROM issued_books")
                issued = self.cursor.fetchall()
                for issue in issued:
                    print(f"Issue ID: {issue[0]}, Member: {issue[1]}, Book: {issue[2]}, Date: {issue[3]}")
            elif choice == '12':
                self.cursor.execute("SELECT * FROM returned_books")
                returned = self.cursor.fetchall()
                for ret in returned:
                    print(f"Return ID: {ret[0]}, Issue ID: {ret[1]}, Return Date: {ret[2]}")
            elif choice == '13':
                self.insert_sample_data()
            elif choice == '14':
                print("Thank you for using Library Management System!")
                self.conn.close()
                sys.exit()
            else:
                print("Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    # Check if pandas is installed
    try:
        import pandas as pd
    except ImportError:
        print("Pandas library is required for some features.")
        print("Please install it using: pip install pandas")
        sys.exit(1)
    
    # Create and run the system
    library_system = LibraryManagementSystem()
    library_system.run()
