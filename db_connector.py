import mysql.connector

class DatabaseConnector:
    def __init__(self, host="localhost", user="root", password="", database="student_registration"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                print("Connected Successfully to the database.")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
    
    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Disconnected Successfully\n")
