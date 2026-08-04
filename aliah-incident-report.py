# storages
list_of_id = []

def submit():
    print("=== SUBMIT NEW REPORT === ")
    name = input("\nEnter reporter name:").strip().lower()
    incident = input("\nEnter incident type (lost id/room issue/lab equipment damage/bullying): ").strip().lower()
    priority = input("\nEnter priority (low/medium/high): ").strip().lower()
    evidence = input("\nIs there evidence attached? (yes/no): ").strip().lower()
    status = input("\nStatus (On Progress/For Review/Completed): ").strip().lower()
    # primarykey_id =

    print("Report submitted successfully.")
    # print("Assigned Report ID: ", primarykey_id)
    print("Report submitted successfully.")

def review():
    print("=== ALL SUBMITTED REPORTS ===")
    # fetch and display all reports from the dictionary

def update():
    print("=== UPDATE REPORT STATUS ===")
    targetID = input("\nReport ID:").strip().lower()
    nameToUpdate = input("\nReporter Name:").strip().lower()
    incidentToUpdate = input("\nEnter incident type:").strip().lower()
    priorityToUpdate = input("\nEnter priority:").strip().lower()
    descriptionToUpdate = input("\nEnter description:").strip().lower()
    evidenceToUpdate = input("\nEnter evidence:").strip().lower()

def count():
    print("=== REPORT STATUS COUNTS === ")
    # fetch and count reports by status, completed and On Progress from the dictionary

def exit_program():
    print("Exiting program.")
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
                # Validation for invalid input (DEFAULT)
                print("Error: Invalid input. Please choose between [1 - 5] only: ")
if __name__ == "__main__":
    main()