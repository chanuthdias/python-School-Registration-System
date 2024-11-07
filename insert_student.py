class InsertRecord:
    def run(self):
        while True:
            try:
                print("Enter Student Record\n")
                studentId = int(input("Enter Student ID here : \n"))
                studentName = str(input("Enter Student Name here : \n"))
                studentAddress = str(input("Enter Student Address here : \n"))
                studentContact = str(input("Enter Student Contact here : \n"))
                print(f"Record Entered: ID={studentId}, Name={studentName}, Address={studentAddress}, Contact={studentContact}")
                break
            except ValueError:
                print("\nInvalid input. Please recheck and enter valid information.\n")