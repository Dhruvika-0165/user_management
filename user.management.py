import sqlite3
#setup database 
def create_table():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            is_admin INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()
#users registration:
def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        print("✅ Registration successful!")
    except sqlite3.IntegrityError:
        print("❌ Username already exists!")
    conn.close()
#user login:
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()

    if user:
        print(f"✅ Login successful! Welcome, {username}!")
        if user[3] == 1:
            admin_menu()
        else:
            user_menu(username)
    else:
        print("❌ Invalid credentials.")
#admin functions
def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. View all users")
        print("2. Delete a user")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == '1':
            view_users()
        elif choice == '2':
            delete_user()
        elif choice == '3':
            break
        else:
            print("Invalid choice.")
def view_users():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT id, username, is_admin FROM users")
    users = c.fetchall()
    for u in users:
        print(f"ID: {u[0]}, Username: {u[1]}, Admin: {'Yes' if u[2] else 'No'}")
    conn.close()

def delete_user():
    user_id = input("Enter user ID to delete: ")
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
    print("✅ User deleted.")
def user_menu(username):
    while True:
        print(f"\n--- User Menu ({username}) ---")
        print("1. View Profile")
        print("2. Logout")

        choice = input("Enter choice: ")

        if choice == '1':
            print(f"Username: {username}")
        elif choice == '2':
            break
        else:
            print("Invalid choice.")
def main():
    create_table()

    while True:
        print("\n=== User Management System ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            register()
        elif choice == '2':
            login()
        elif choice == '3':
            break
        else:
            print("Invalid choice.")
if __name__ == '__main__':
    main()
def create_admin():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)", 
                  ('admin', 'admin123', 1))
        conn.commit()
    except sqlite3.IntegrityError:
        pass  # Admin already exists
    conn.close()

create_table()
create_admin()
