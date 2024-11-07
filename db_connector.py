import mysql.connector

class DatabaseConnector:
    def __init__(self, host="localhost", user="root", password=""):
        self.host = host
        self.user = user
        self.password = password
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            if self.connection.is_connected():
                print("Connected Successfully")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
    
    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Disconnected Successfully")

# Usage example
db_connector = DatabaseConnector()
db_connector.connect()
db_connector.disconnect()
