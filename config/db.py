import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="itachi",
        database="complaint_system"
    )
    return connection