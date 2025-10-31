import psycopg2
# connecting to postgreSQL
conn = psycopg2.connect(
    host ="localhost",
    database = "Bincom_test",
    user = "postgres", 
    password = "081242"
)

cursor = conn.cursor()

# Creating the table
cursor.execute("""
               CREATE TABLE IF NOT EXISTS color_frequency(
               id SERIAL PRIMARY KEY,
               color VARCHAR(50),
               frequency INT
);
""")

conn.commit()
# preparing data 
color_counts = {
    "Blue": 26,
    "white": 26,
    "Yellow": 5,
    "Pink": 5,
    "Green": 9,
    "Red": 9,
    "orange": 9,
    "brown": 6,
    "cream": 2,
    "ash": 1,
    "black": 1
}
#  inserting to database 
for color, freq in color_counts.items():
    cursor.execute(
        "INSERT INTO color_frequency (color, frequency) VALUES (%s, %s)",
        (color, freq)
    )
conn.commit()

# checking data
cursor.execute("SELECT * FROM color_frequency")
rows = cursor.fetchall()
for row in rows:
    print(row)

# closing connection
cursor.close()
conn.close()

