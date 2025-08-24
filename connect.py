import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Password1", 
    database="fuel_db"         
)
print("Connected to MySQL")
conn.close()
