from insert_student import InsertRecord
from db_connector import DatabaseConnector

class Main_Menu:
    def __init__(self):
        # Initialize and connect to the database
        self.db_connector = DatabaseConnector()
        self.db_connector.connect()
        self.insert_record = InsertRecord(self.db_connector)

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
                    print("Option to Show all Students selected.\n")
                    # Code for showing all students would go here
                elif inputValue1 == 3:
                    print("Option to Update Student selected.\n")
                    # Code for updating a student would go here
                elif inputValue1 == 4:
                    print("Option to Delete Student selected.\n")
                    # Code for deleting a student would go here
                elif inputValue1 == 5:
                    print("Option to Exit selected.")
                    self.db_connector.disconnect()
                    break
            except ValueError:
                print("\nInvalid choice. Please select 1, 2, 3, 4, or 5.\n")