from insert_student import InsertRecord

class Main_Menu:
    def run(self):
        insert_record = InsertRecord()
        while True:
            print("Welcome to School Registration System")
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
                    print("Option to Enter Student selected.\n")
                    insert_record.run()
                elif inputValue1 == 2:
                    print("Option to Show all Students selected.\n")
                elif inputValue1 == 3:
                    print("Option to Update Student selected.\n")
                elif inputValue1 == 4:
                    print("Option to Delete Student selected.\n")
                elif inputValue1 == 5:
                    print("Option to Exit selected.")
                    break
            except ValueError:
                print("\nInvalid choice. Please select 1, 2, 3, 4, or 5.\n")