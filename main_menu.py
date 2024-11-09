from insert_student import InsertRecord
from read_student import ReadRecord
from update_student import UpdateRecord
from delete_student import DeleteRecord
from db_connector import DatabaseConnector

class Main_Menu:
    def __init__(self):
        # Initialize and connect to the database
        self.db_connector = DatabaseConnector()
        self.db_connector.connect()
        
        # Initialize InsertRecord and ReadRecord with the database connector
        self.insert_record = InsertRecord(self.db_connector)
        self.display_students = ReadRecord(self.db_connector)
        self.update_student = UpdateRecord(self.db_connector)
        self.delete_student = DeleteRecord(self.db_connector)

    def run(self):
        while True:
            print("\nWelcome to School Registration System")
            print("=====================================\n")
            print("MENU\n")
            print("1. Enter Student")
            print("2. Show all Students")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Exit\n")

            try:
                inputValue1 = int(input("Enter your choice as 1, 2, 3, 4, or 5: "))
                
                if inputValue1 == 1:
                    self.insert_record.run()
                elif inputValue1 == 2:
                    self.display_students.run()
                elif inputValue1 == 3:
                    self.update_student.run()
                elif inputValue1 == 4:
                    self.delete_student.run()
                elif inputValue1 == 5:
                    print("\nExiting the program.\n")
                    self.db_connector.disconnect()
                    break
                else:
                    print("\nInvalid choice. Please select a number between 1 and 5.\n")
            except ValueError:
                print("\nInvalid choice. Please enter a valid integer between 1 and 5.\n")
