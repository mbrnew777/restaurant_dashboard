import pandas as pd
import mysql.connector

# Path to CSV (adjust username if not "ABC")
csv_path = r"C:\Users\ABC\Desktop\reviews.csv"

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="restaurant_db"
)
cursor = conn.cursor()

# Load CSV
df = pd.read_csv(csv_path)

# Clean Data
df = df.dropna()
df['review_text'] = df['review_text'].str.strip()
df = df[df['rating'].between(1, 5)]

# Insert into DB
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO reviews (review_id, customer_name, review_text, rating, date)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        customer_name=VALUES(customer_name),
        review_text=VALUES(review_text),
        rating=VALUES(rating),
        date=VALUES(date)
    """, tuple(row))

conn.commit()
cursor.close()
conn.close()
print("✅ Data imported successfully from Desktop!")
