import json
import os
from datetime import datetime

# ---------------- Configuration ---------------- #
DATA_DIR = "study_data"

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# ---------------- Helper Functions ---------------- #

def get_student_file(student_name):
    """Return the path to the JSON file for a student."""
    safe_name = student_name.replace(" ", "_")
    return os.path.join(DATA_DIR, f"{safe_name}.json")

def load_data(student_name):
    file_path = get_student_file(student_name)
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)
    else:
        return []

def save_data(student_name, data):
    file_path = get_student_file(student_name)
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- Core Functions ---------------- #

def add_study_session(student_name):
    subject = input("Enter subject: ")
    duration = input("Enter duration in minutes: ")
    notes = input("Any notes? ")

    session = {
        "subject": subject,
        "duration": duration,
        "notes": notes,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    data = load_data(student_name)
    data.append(session)
    save_data(student_name, data)
    print("Study session added!\n")

def view_study_sessions(student_name):
    data = load_data(student_name)
    if not data:
        print("No study sessions found.\n")
        return
    for i, session in enumerate(data, 1):
        print(f"{i}. [{session['date']}] {session['subject']} - {session['duration']} min")
        if session['notes']:
            print(f"   Notes: {session['notes']}")
    print()

# ---------------- Main Program ---------------- #

def main():
    student_name = input("Enter your name: ")

    while True:
        print("\nStudy Tracker Menu:")
        print("1. Add Study Session")
        print("2. View Study Sessions")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_study_session(student_name)
        elif choice == "2":
            view_study_sessions(student_name)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()