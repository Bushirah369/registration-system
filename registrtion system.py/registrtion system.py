def student_system():
    # Dictionary to store students: {ID: Name}
    students = {}

    while True:
        print("\n--- Student Registration System ---")
        print("1. Add Student")
        print("2. Delete Student")
        print("3. View All Students")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")

        if choice == '1':
            student_id = input("Enter Student ID: ")
            if student_id in students:
                print(f"Error: Student with ID {student_id} already exists.")
            else:
                name = input("Enter Student Name: ")
                students[student_id] = name
                print(f"Student '{name}' added successfully!")

        elif choice == '2':
            student_id = input("Enter Student ID to delete: ")
            if student_id in students:
                removed_name = students.pop(student_id)
                print(f"Student '{removed_name}' (ID: {student_id}) has been removed.")
            else:
                print("Error: Student ID not found.")

        elif choice == '3':
            if not students:
                print("The system is currently empty.")
            else:
                print("\nRegistered Students:")
                for s_id, s_name in students.items():
                    print(f"ID: {s_id} | Name: {s_name}")

        elif choice == '4':
            print("Exiting system. Goodbye!")
            break
        
        else:
            print("Invalid selection. Please try again.")

# Run the system
if __name__ == "__main__":
    student_system()