def submit():
    print("Submit a new report")

def review():
    print("Review all submitted reports")

def update():
    print("Update report status")

def count():
    print("Count reports by status")

def exit_program():
    print("Exiting program...")
    return False

def main():
    running = True

    while running:
        print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
        print("[1] Submit a new report")
        print("[2] Review all submitted reports")
        print("[3] Update report status")
        print("[4] Count reports by status")
        print("[5] Exit")
        print("=================================================")

        choice_input = input("ENTER YOUR CHOICE: ").strip()

        try:
            choice = int(choice_input)
        except ValueError:
            print("Error: Invalid input. Please choose between [1 - 5] only: ")
            continue

        match choice:
            case 1:
                submit()
            case 2:
                review()
            case 3:
                update()
            case 4:
                count()
            case 5:
                running = exit_program()
            case _:
                print("Error: Invalid input. Please choose between [1 - 5] only: ")
if __name__ == "__main__":
    main()