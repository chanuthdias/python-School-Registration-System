import mysql

class ReadRecord:
    def __init__(self, db_connector):
        self.db_connector = db_connector

    def display_students(self):
        # Check if the connection is active and reconnect if necessary
        if self.db_connector.connection is None or not self.db_connector.connection.is_connected():
            print("Reconnecting to the database...")
            self.db_connector.connect()
        
        cursor = self.db_connector.connection.cursor()
        try:
            # Query to select all records from the students table
            sql = "SELECT studentId, studentName, studentAddress, studentContact FROM students"
            cursor.execute(sql)
            
            # Fetch all rows and display them
            records = cursor.fetchall()
            if records:
                print("\nStudent Records:")
                for row in records:
                    print(f"ID: {row[0]}, Name: {row[1]}, Address: {row[2]}, Contact: {row[3]}")
            else:
                print("\nNo records found in the students table.")
                
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()

    def run(self):
        # Display all student records
        self.display_students()
