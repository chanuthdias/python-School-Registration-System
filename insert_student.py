import mysql

class InsertRecord:
    def __init__(self, db_connector):
        self.db_connector = db_connector

    def insert_student(self, studentId, studentName, studentAddress, studentContact):
        # Check if the connection is active and reconnect if necessary
        if self.db_connector.connection is None or not self.db_connector.connection.is_connected():
            print("Reconnecting to the database...")
            self.db_connector.connect()
        
        cursor = self.db_connector.connection.cursor()
        try:
            # Insert data into the students table
            sql = "INSERT INTO students (studentId, studentName, studentAddress, studentContact) VALUES (%s, %s, %s, %s)"
            values = (studentId, studentName, studentAddress, studentContact)
            cursor.execute(sql, values)
            self.db_connector.connection.commit()
            print("Record inserted successfully.")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()

    def run(self):
        while True:
            try:
                print("\nEnter Student Record\n")
                studentId = str(input("Enter Student ID here: "))
                studentName = str(input("Enter Student Name here: "))
                studentAddress = str(input("Enter Student Address here: "))
                studentContact = str(input("Enter Student Contact here: "))
                
                # Call insert_student to save data to the database
                self.insert_student(studentId, studentName, studentAddress, studentContact)
                break
            except ValueError:
                print("\nInvalid input. Please recheck and enter valid information.\n")
