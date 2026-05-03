import mysql.connector

def get_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="example123",
        database="social_media",
        port=3306,
        use_pure=True
    )
    print("Database Connected")
    return conn