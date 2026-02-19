"""Command-line interface for the student manager application."""



from student_service import StudentService




def show_help() -> None:
    print("\nCommands:")
    print("  help    : show this help")
    print("  list    : display all students")
    print("  add     : add a student")
    print("  remove  : remove a student")
    print("  export  : export students to a file")
    print("  quit    : exit the program\n")


def ask_non_empty(prompt: str) -> str:
    """Ask user input until they provide a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input ne peut pas vide")


def ask_format() -> str:
    """Ask export format until user enters csv or json."""
    while True:
        fmt = input("Format (csv/json): ").strip().lower()
        if fmt in ("csv", "json"):
            return fmt
        print("Invalid format. utiliser 'csv' or 'json'.")



def main() -> None:
    service = StudentService()

    print("Student List Manager")


    while True:
        command = input("> ").strip().lower()

        if command == "help":
            show_help()

        elif command == "list":
            service.print_list()

        elif command == "add":
            student_id = ask_non_empty("Student id: ")
            name = ask_non_empty("Student name: ")

            ok = service.add_student(student_id, name)
            if ok:
                print(f"Student '{name}' added.")
            else:
                print(f"A student with id '{student_id}' already exists.")

        elif command == "remove":
            student_id = ask_non_empty("Student id to remove: ")

            ok = service.remove_student(student_id)
            if ok:
                print(f"Student with id '{student_id}' removed.")
            else:
                print(f"No student found with id '{student_id}'.")

        elif command == "export":
            fmt = ask_format()
            path = ask_non_empty("File path: ")

            try:
                if fmt == "csv":
                    service.export_students_csv(path)
                    print(f"Students exported to CSV file '{path}'.")
                else:
                    service.export_students_json(path)
                    print(f"Students exported to JSON file '{path}'.")
            except Exception as e:
                print(f"Export failed: {e}")

        elif command in ("quit", "exit"):

            print("see you")

            break

        elif command == "":
            continue
<<<<<<< HEAD
        elif command.startswith("export-json "):
            path = command.split(" ")[1]
            student_service.export_students_json(path)
            print(f"Students exported to {path}")
        
=======
        elif command.startswith("export-xml "):
            path = command.split(" ")[1]
            student_service.export_students_xml(path)
            print(f"Students exported to {path}")
>>>>>>> feature/export-a

        else:
            print("Unknown command")


if __name__ == "__main__":
    main()

