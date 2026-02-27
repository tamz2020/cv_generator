import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="my_username",
        password="my_password",
        database="cv_database"
    )

    if conn.is_connected():
        print("Successfully connected to the database!")
        cursor = conn.cursor()

        cursor.execute("SELECT VERSION()")
        db_version = cursor.fetchone()
        print(f"Database version: {db_version[0]}")

except mysql.connector.Error as error:
    print(f"Error: {error}")

finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("Connection closed.")


