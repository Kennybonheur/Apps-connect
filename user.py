from configuration import get_db
print("Fetching users...")
def read_users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    print("Users fetched:")
    result = cursor.fetchall()
    if not result:
        print("No users found.")
    else:
        print(f"Found {len(result)} users:")
        for row in result:
            print(row)
    conn.close() # ✅ Close AFTER processing
# 🔹 Program entry point (MUST be at bottom)
if __name__ == "__main__":
    read_users()