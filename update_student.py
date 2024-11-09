import mysql

class UpdateRecord:
    def __init__(self, db_connector):
        self.db_connector = db_connector

    def update_student(self, studentId, studentName, studentAddress, studentContact):
        # Check if the connection is active and reconnect if necessary
        if self.db_connector.connection is None or not self.db_connector.connection.is_connected():
            print("Reconnecting to the database...")
            self.db_connector.connect()
        
        cursor = self.db_connector.connection.cursor()
        try:
            # Update data in the students table where studentId matches
            sql = """
                UPDATE students 
                SET studentName = %s, studentAddress = %s, studentContact = %s 
                WHERE studentId = %s
            """
            values = (studentName, studentAddress, studentContact, studentId)
            cursor.execute(sql, values)
            
            if cursor.rowcount > 0:
                self.db_connector.connection.commit()
                print("Record updated successfully.")
            else:
                print("\nNo record found with the provided Student ID.")
                
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()

    def run(self):
        while True:
            try:
                print("\nUpdate Student Record\n")
                studentId = str(input("Enter Student ID to update: "))
                studentName = str(input("Enter new Student Name: "))
                studentAddress = str(input("Enter new Student Address: "))
                studentContact = str(input("Enter new Student Contact: "))
                
                # Call update_student to update data in the database
                self.update_student(studentId, studentName, studentAddress, studentContact)
                break
            except ValueError:
                print("\nInvalid input. Please recheck and enter valid information.\n")
