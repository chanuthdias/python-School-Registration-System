import mysql

class DeleteRecord:
    def __init__(self, db_connector):
        self.db_connector = db_connector

    def delete_student(self, studentId):
        # Check if the connection is active and reconnect if necessary
        if self.db_connector.connection is None or not self.db_connector.connection.is_connected():
            print("Reconnecting to the database...")
            self.db_connector.connect()
        
        cursor = self.db_connector.connection.cursor()
        try:
            # Delete data from the students table where studentId matches
            sql = "DELETE FROM students WHERE studentId = %s"
            values = (studentId,)
            cursor.execute(sql, values)
            
            if cursor.rowcount > 0:
                self.db_connector.connection.commit()
                print("Record deleted successfully.")
            else:
                print("\nNo record found with the provided Student ID.")
                
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()

    def run(self):
        while True:
            try:
                print("\nDelete Student Record\n")
                studentId = int(input("Enter Student ID to delete: "))
                
                # Call delete_student to remove the data from the database
                self.delete_student(studentId)
                break
            except ValueError:
                print("\nInvalid input. Please enter a valid Student ID.\n")
