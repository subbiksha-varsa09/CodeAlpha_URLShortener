import os
from dotenv import load_dotenv
import mysql.connector

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))


# Database connection
def get_connection():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )


# Save a new URL
def save_url(short_code, original_url):
    connection = get_connection()
    cursor = connection.cursor(buffered=True)

    cursor.execute(
        "INSERT INTO urls (short_code, original_url) VALUES (%s, %s)",
        (short_code, original_url)
    )

    connection.commit()

    cursor.close()
    connection.close()


# Get original URL using short code
def get_original_url(short_code):
    connection = get_connection()
    cursor = connection.cursor(buffered=True)

    cursor.execute(
        "SELECT original_url FROM urls WHERE short_code = %s",
        (short_code,)
    )

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result:
        return result[0]

    return None


# Check whether URL already exists
def get_short_code(original_url):
    connection = get_connection()
    cursor = connection.cursor(buffered=True)

    cursor.execute(
        "SELECT short_code FROM urls WHERE original_url = %s",
        (original_url,)
    )

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result:
        return result[0]

    return None

def short_code_exists(short_code):
    connection = get_connection()
    cursor = connection.cursor(buffered=True)

    cursor.execute(
        "SELECT short_code FROM urls WHERE short_code = %s",
        (short_code,)
    )

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result is not None




