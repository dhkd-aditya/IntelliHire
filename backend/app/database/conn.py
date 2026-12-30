import mysql.connector
from mysql.connector import pooling
from app.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)



db_pool = pooling.MySQLConnectionPool(
    pool_name="intellihire_pool",
    pool_size=5,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD
)


def get_db_connection():
    connection = db_pool.get_connection()

    return connection


def test_db_connection():

    connection = None

    try:
        connection = get_db_connection()

        if connection.is_connected():
            print("MySQL database connected successfully!")

    except mysql.connector.Error as error:

        print("Database connection failed:", error)

    finally:

        if connection is not None and connection.is_connected():
            connection.close()




def get_db():

    connection = get_db_connection()

    try:
        yield connection

    finally:
        connection.close()

