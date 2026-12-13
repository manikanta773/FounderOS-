import psycopg2
conn = psycopg2.connect(
    host="localhost",
    database="Founderos",
    user="postgres",
    password="Manikanta@12"
)
print("Database Connected Successfully")