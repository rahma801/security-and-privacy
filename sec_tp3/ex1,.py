# EXERCISE 01: ACCESS CONTROL MODELS
 
# PART A: DISCRETIONARY ACCESS CONTROL (DAC)
 

# 1. Create users
users = ["Alice", "Bob", "Charlie"]

# 2. Create resource and assign owner
resource = "grades.txt"
owner = "Alice"

# 3. Store permissions
permissions = {
    "Alice": ["read", "write"]
}


# Grant permission to another user
def grant_access(owner_name, resource_name, user, permission):

    if owner_name != owner:
        print("Access denied: Only the owner can grant permission.")
        return

    if permission not in ["read", "write"]:
        print("Invalid permission.")
        return

    if user not in users:
        print("User does not exist.")
        return

    if user not in permissions:
        permissions[user] = []

    if permission not in permissions[user]:
        permissions[user].append(permission)

    print(user, "received", permission, "permission on", resource_name)


# Check DAC access
def check_dac_access(user, resource, permission):

    if user in permissions and permission in permissions[user]:
        return True

    return False


# Test DAC
print("\n========== PART A: DAC ==========")

print("Before granting permission:")
print("Bob read:", check_dac_access("Bob", resource, "read"))

grant_access("Alice", resource, "Bob", "read")

print("\nAfter granting permission:")
print("Bob read:", check_dac_access("Bob", resource, "read"))
print("Bob write:", check_dac_access("Bob", resource, "write"))


 
# PART B: ROLE-BASED ACCESS CONTROL (RBAC)
 
 # 1. Define roles and permissions
roles = {

    "Student": [
        "view_courses",
        "submit_assignment"
    ],

    "Teacher": [
        "view_courses",
        "view_grades",
        "edit_grades"
    ],

    "Administrator": [
        "view_courses",
        "view_grades",
        "edit_grades",
        "manage_users"
    ]
}


# 2. Assign roles to users
user_roles = {
    "Alice": "Student",
    "Bob": "Teacher",
    "Charlie": "Administrator"
}


# 3. Check RBAC access
def check_rbac_access(user, permission):

    if user not in user_roles:
        return False

    role = user_roles[user]

    if permission in roles[role]:
        return True

    return False


# Test RBAC
print("\n========== PART B: RBAC ==========")

print("Can Alice edit grades?",
      check_rbac_access("Alice", "edit_grades"))

print("Can Bob view grades?",
      check_rbac_access("Bob", "view_grades"))

print("Can Charlie manage users?",
      check_rbac_access("Charlie", "manage_users"))


# PART C: MANDATORY ACCESS CONTROL (MAC)
 

# 1. Define security levels
security_levels = {
    "Public": 1,
    "Confidential": 2,
    "Restricted": 3
}


# 2. Assign clearance levels to users
user_clearance = {
    "Alice": 1,
    "Bob": 2,
    "Charlie": 3
}


# 3. Assign security labels to resources
resource_labels = {
    "courses.txt": "Public",
    "students.txt": "Confidential",
    "exams.txt": "Restricted"
}


# 4. Check MAC access
def check_mac_access(user, resource):

    if user not in user_clearance:
        return False

    if resource not in resource_labels:
        return False

    user_level = user_clearance[user]

    resource_level = security_levels[resource_labels[resource]]

    if user_level >= resource_level:
        return True

    return False


# Test MAC
print("\n========== PART C: MAC ==========")

print("Alice accessing courses:",
      check_mac_access("Alice", "courses.txt"))

print("Alice accessing exams:",
      check_mac_access("Alice", "exams.txt"))

print("Charlie accessing exams:",
      check_mac_access("Charlie", "exams.txt"))


# PART D: ATTRIBUTE-BASED ACCESS CONTROL (ABAC)
 
# 1. Define user attributes
users_attributes = {

    "Alice": {
        "role": "Student",
        "department": "Computer Science"
    },

    "Bob": {
        "role": "Teacher",
        "department": "Computer Science"
    },

    "Charlie": {
        "role": "Teacher",
        "department": "Medicine"
    }
}


# 2. Check ABAC access
def check_abac_access(user, time):

    if user not in users_attributes:
        return False

    role = users_attributes[user]["role"]

    department = users_attributes[user]["department"]

    # Access is allowed only if all conditions are true
    if (role == "Teacher"
        and department == "Computer Science"
        and "08:00" <= time <= "12:00"):

        return True

    return False


# Test ABAC
print("\n========== PART D: ABAC ==========")

print("Bob at 09:00:",
      check_abac_access("Bob", "09:00"))

print("Charlie at 09:00:",
      check_abac_access("Charlie", "09:00"))

print("Bob at 14:00:",
      check_abac_access("Bob", "14:00"))


# PART E: COMPARISON BETWEEN RBAC AND ABAC
 

print("\n========== PART E: RBAC vs ABAC ==========")

# Test case 1
print("\nTest 1: Bob at 09:00")

rbac_result = check_rbac_access("Bob", "view_grades")
abac_result = check_abac_access("Bob", "09:00")

print("RBAC:", rbac_result)
print("ABAC:", abac_result)


# Test case 2
print("\nTest 2: Bob at 14:00")

rbac_result = check_rbac_access("Bob", "view_grades")
abac_result = check_abac_access("Bob", "14:00")

print("RBAC:", rbac_result)
print("ABAC:", abac_result)


# Test case 3
print("\nTest 3: Charlie at 09:00")

rbac_result = check_rbac_access("Charlie", "view_grades")
abac_result = check_abac_access("Charlie", "09:00")

print("RBAC:", rbac_result)
print("ABAC:", abac_result)


# END OF EXERCISE 01
 
