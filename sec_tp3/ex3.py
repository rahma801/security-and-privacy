# exrcise 03 : identity and access managment

roles = {
    "Student": ["View courses", "Submit assignments"],
    "Teacher": ["View courses", "Manage courses", "Grade assignments"],
    "Administrator": ["Manage users", "Manage courses", "View reports"]
}

users = {
    "S001": {"name": "Ali", "role": "Student", "department": "Big Data", "status": "active"},
    "T001": {"name": "Mona", "role": "Teacher", "department": "Computer Science", "status": "active"},
    "A001": {"name": "Omar", "role": "Administrator", "department": "IT", "status": "active"},
    "S002": {"name": "Sara", "role": "Student", "department": "Security", "status": "active"}
}

audit_log = ["Loaded four sample users"]

while True:
    print("\n1 Create user | 2 Assign/change role | 3 Display permissions")
    print("4 Update department/status | 5 Deactivate account | 6 Display audit log | 0 Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        uid = input("Unique user ID: ")
        if uid in users:
            print("This ID is already in use")
            continue

        name = input("Name: ")
        role = input("Role (Student/Teacher/Administrator): ")

        if role not in roles:
            print("Invalid role")
            continue

        users[uid] = {
            "name": name,
            "role": role,
            "department": "Not specified",
            "status": "active"
        }
        audit_log.append(f"Created account {uid} with role {role}")
        print("Account created")

    elif choice == "2":
        uid = input("User ID: ")
        if uid not in users:
            print("User not found")
            continue

        role = input("New role (Student/Teacher/Administrator): ")
        if role not in roles:
            print("Invalid role")
            continue

        old_role = users[uid]["role"]
        users[uid]["role"] = role
        audit_log.append(f"Changed role for {uid} from {old_role} to {role}")
        print("Role changed")

    elif choice == "3":
        uid = input("User ID: ")

        if uid not in users:
            print("User not found")
        elif users[uid]["status"] == "inactive":
            print("Access denied: account is inactive")
        else:
            role = users[uid]["role"]
            permissions = ", ".join(roles[role])
            print(f"{users[uid]['name']} ({role}): {permissions}")

    elif choice == "4":
        uid = input("User ID: ")
        if uid not in users:
            print("User not found")
            continue

        department = input("New department (blank to keep current): ")
        status = input("Status, active or inactive (blank to keep current): ")

        if department:
            users[uid]["department"] = department
        if status in ("active", "inactive"):
            users[uid]["status"] = status

        audit_log.append(f"Updated information for {uid}")
        print("Information updated")

    elif choice == "5":
        uid = input("User ID: ")
        if uid not in users:
            print("User not found")
        else:
            users[uid]["status"] = "inactive"
            audit_log.append(f"Deactivated account {uid}")
            print("Account deactivated; access denied")

    elif choice == "6":
        print("\nAudit log:")
        for entry in audit_log:
            print("-", entry)

    elif choice == "0":
        print("Goodbye")
        break

    else:
        print("Invalid menu choice")