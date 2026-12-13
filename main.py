from database import get_connection
conn = get_connection()

if conn:
    print("Database connected Successfulyy..")
    conn.close()
    