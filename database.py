import sqlite3

# إنشاء قاعدة البيانات
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# إنشاء جدول الطلبات
cursor.execute("""
CREATE TABLE IF NOT EXISTS requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    request_type TEXT NOT NULL,
    book_title TEXT NOT NULL,
    author TEXT,
    details TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("✅ Database and table created successfully")
