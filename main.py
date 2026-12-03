import pandas as pd

LIMIT = 16                
FILE_NAME = "workload.csv"
def load_data():
    try:
        df = pd.read_csv(FILE_NAME)
    except FileNotFoundError:
        print(FILE_NAME, "not found. Creating it with the default data.")
        data = {
            "Faculty": ["Dr. Sharma", "Dr. Sharma", "Dr. Verma",
                        "Dr. Verma", "Dr. Verma", "Dr. Iyer"],
            "Subject": ["DAA", "DBMS", "OOP", "Maths", "Lab", "Networks"],
            "Hours": [6, 5, 6, 6, 6, 4],
        }
        df = pd.DataFrame(data)
        df.to_csv(FILE_NAME, index=False)
    return df

def get_totals(df):
    totals = df.groupby("Faculty", sort=False)["Hours"].sum()
    return totals.to_dict()

def read_hours(message):
    text = input(message).strip()
    if text.isdigit() and int(text) > 0:
        return int(text)
    print("Hours must be a positive whole number.")
    return None

def show_summary(df):
    totals = get_totals(df)
    for name in totals:
        hours = totals[name]
        if hours > LIMIT:
            print(name, ":", hours, "hours - OVERLOADED by", hours - LIMIT, "hours")
        else:
            print(name, ":", hours, "hours (" + str(LIMIT - hours), "free)")

def assign_subject(df):
    faculty = input("Faculty: ").strip()
    subject = input("Subject: ").strip()
    hours = read_hours("Hours: ")

    if hours is None:
        return
    if subject == "":
        print("Subject cannot be empty.")
        return

    totals = get_totals(df)
    name = None
    for f in totals:
        if f.lower() == faculty.lower():
            name = f
    if name is None:
        print("Faculty not found.")
        return

    new_total = totals[name] + hours

    if new_total > LIMIT:
        print("Cannot assign:", name, "would have", new_total,
              "hours, exceeding the", str(LIMIT) + "-hour limit.")
        return

    df.loc[len(df)] = [name, subject, hours]

    if new_total == LIMIT:
        print("Assigned.", name, "now has", new_total, "hours (limit reached).")
    else:
        print("Assigned.", name, "now has", new_total,
              "hours (" + str(LIMIT - new_total), "free).")

def find_free_faculty(df):
    needed = read_hours("Hours needed: ")
    if needed is None:
        return

    totals = get_totals(df)
    available = {}
    for name in totals:
        free = LIMIT - totals[name]
        if free >= needed:
            available[name] = free

    if len(available) == 0:
        print("No faculty available for", needed, "hours.")
    else:
        print("Faculty available for", needed, "hours:")
        for name in available:
            print(name, ":", available[name], "free")

def main():
    df = load_data()

    while True:
        print()
        print("===== Faculty Workload Management System =====")
        print("1. Show workload summary")
        print("2. Assign subject")
        print("3. Find faculty with free hours")
        print("4. Exit")
        choice = input("Enter choice: ").strip()
        print()

        if choice == "1":
            show_summary(df)
        elif choice == "2":
            assign_subject(df)
        elif choice == "3":
            find_free_faculty(df)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


main()
