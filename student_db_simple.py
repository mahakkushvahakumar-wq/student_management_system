import sqlite3

# Database file name
DB_FILE = "student_records_simple.db"

def create_connection():
    """Create a database connection."""
    try:
        conn = sqlite3.connect(DB_FILE)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def create_table():
    """Create the student table if it doesn't exist."""
    conn = create_connection()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                branch TEXT NOT NULL,
                city TEXT NOT NULL
            )
        ''')
        conn.commit()
        print("✓ Database table created successfully!")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")
    finally:
        conn.close()

def add_student(name, branch, city):
    """Add a new student record."""
    conn = create_connection()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO students (name, branch, city)
            VALUES (?, ?, ?)
        ''', (name, branch, city))
        conn.commit()
        print(f"✓ Student '{name}' added successfully! (ID: {cursor.lastrowid})")
    except sqlite3.Error as e:
        print(f"Error adding student: {e}")
    finally:
        conn.close()

def view_all_students():
    """Display all student records."""
    conn = create_connection()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students')
        rows = cursor.fetchall()
        
        if rows:
            print("\n" + "="*60)
            print("STUDENT RECORDS")
            print("="*60)
            print(f"{'ID':<5} {'Name':<20} {'Branch':<20} {'City':<15}")
            print("-"*60)
            for row in rows:
                print(f"{row[0]:<5} {row[1]:<20} {row[2]:<20} {row[3]:<15}")
            print("="*60)
            print(f"Total Students: {len(rows)}\n")
        else:
            print("\n✗ No student records found.\n")
    except sqlite3.Error as e:
        print(f"Error retrieving students: {e}")
    finally:
        conn.close()

def search_student(student_id):
    """Search for a student by ID."""
    conn = create_connection()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        row = cursor.fetchone()
        
        if row:
            print("\n" + "="*60)
            print("STUDENT DETAILS")
            print("="*60)
            print(f"ID:       {row[0]}")
            print(f"Name:     {row[1]}")
            print(f"Branch:   {row[2]}")
            print(f"City:     {row[3]}")
            print("="*60 + "\n")
        else:
            print(f"\n✗ No student found with ID: {student_id}\n")
    except sqlite3.Error as e:
        print(f"Error searching student: {e}")
    finally:
        conn.close()

def update_student(student_id, name=None, branch=None, city=None):
    """Update a student record."""
    conn = create_connection()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        
        # Get current data
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        row = cursor.fetchone()
        
        if not row:
            print(f"\n✗ No student found with ID: {student_id}\n")
            conn.close()
            return
        
        # Use new values or keep existing
        name = name if name else row[1]
        branch = branch if branch else row[2]
        city = city if city else row[3]
        
        cursor.execute('''
            UPDATE students
            SET name = ?, branch = ?, city = ?
            WHERE id = ?
        ''', (name, branch, city, student_id))
        conn.commit()
        print(f"\n✓ Student ID {student_id} updated successfully!\n")
    except sqlite3.Error as e:
        print(f"Error updating student: {e}")
    finally:
        conn.close()

def delete_student(student_id):
    """Delete a student record."""
    conn = create_connection()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT name FROM students WHERE id = ?', (student_id,))
        row = cursor.fetchone()
        
        if not row:
            print(f"\n✗ No student found with ID: {student_id}\n")
            conn.close()
            return
        
        student_name = row[0]
        cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
        conn.commit()
        print(f"\n✓ Student '{student_name}' (ID: {student_id}) deleted successfully!\n")
    except sqlite3.Error as e:
        print(f"Error deleting student: {e}")
    finally:
        conn.close()

def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("STUDENT MANAGEMENT SYSTEM (No External Dependencies)")
    print("="*60)
    print("1. Add a new student")
    print("2. View all students")
    print("3. Search student by ID")
    print("4. Update student details")
    print("5. Delete a student")
    print("6. Exit")
    print("="*60)

def main():
    """Main function to run the program."""
    # Create the table when the program starts
    create_table()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            print("\n--- Add New Student ---")
            try:
                name = input("Enter student name: ").strip()
                branch = input("Enter branch: ").strip()
                city = input("Enter city: ").strip()
                
                if name and branch and city:
                    add_student(name, branch, city)
                else:
                    print("✗ All fields are required!\n")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == '2':
            view_all_students()
        
        elif choice == '3':
            print("\n--- Search Student ---")
            try:
                student_id = int(input("Enter student ID: ").strip())
                search_student(student_id)
            except ValueError:
                print("✗ Please enter a valid ID!\n")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == '4':
            print("\n--- Update Student ---")
            try:
                student_id = int(input("Enter student ID: ").strip())
                name = input("Enter new name (leave blank to keep current): ").strip()
                branch = input("Enter new branch (leave blank to keep current): ").strip()
                city = input("Enter new city (leave blank to keep current): ").strip()
                
                update_student(student_id, name or None, branch or None, city or None)
            except ValueError:
                print("✗ Please enter a valid ID!\n")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == '5':
            print("\n--- Delete Student ---")
            try:
                student_id = int(input("Enter student ID: ").strip())
                confirm = input(f"Are you sure you want to delete student ID {student_id}? (yes/no): ").strip().lower()
                if confirm == 'yes':
                    delete_student(student_id)
                else:
                    print("✗ Deletion cancelled.\n")
            except ValueError:
                print("✗ Please enter a valid ID!\n")
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == '6':
            print("\n✓ Thank you for using Student Management System. Goodbye!\n")
            break
        
        else:
            print("\n✗ Invalid choice! Please enter 1-6.\n")

if __name__ == "__main__":
    main()
