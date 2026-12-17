# EXERCISE 02: AUTHENTICATION METHODS

# Import required libraries
import hashlib
import secrets
import hmac


# PART A: PASSWORD-BASED AUTHENTICATION


# 1. Create a fictitious user account
username = "student01"

# Test password (not a real password)
password = "TestPass123!"

# 2. Generate a random salt
salt = secrets.token_bytes(16)

# 3. Generate password hash
password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt,
    600000
)

# 4. Store only salt and hash
stored_salt = salt
stored_hash = password_hash


# 5. Password verification function
def verify_password(input_password):

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        input_password.encode(),
        stored_salt,
        600000
    )

    return hmac.compare_digest(
        new_hash,
        stored_hash
    )


# 6. Test password verification
print("\n========== PART A: PASSWORD AUTHENTICATION ==========")

print("Correct password:",
      verify_password("TestPass123!"))

print("Incorrect password:",
      verify_password("WrongPassword"))



# PART B: ONE-TIME PASSWORD (OTP) SIMULATION
 

# 1. Generate a six-digit OTP
otp = f"{secrets.randbelow(1000000):06d}"

# 2. Display the generated code
print("\n========== PART B: OTP SIMULATION ==========")

print("Your OTP code is:", otp)

# 3. Set maximum attempts
attempts = 3

# 4. Track OTP usage
used = False

# 5. Verify OTP
while attempts > 0 and used == False:

    user_code = input("Enter OTP: ")

    if user_code == otp:

        print("OTP verified successfully!")

        used = True

    else:

        attempts = attempts - 1

        print("Incorrect OTP.")

        print("Attempts remaining:", attempts)


# 6. Display final result
if used == False:

    print("OTP verification failed.")



# PART C: MULTI-FACTOR AUTHENTICATION (MFA)
 

# 1. OTP verification function
def verify_otp(user_code, correct_otp):

    return hmac.compare_digest(
        user_code,
        correct_otp
    )


# 2. MFA function
def check_mfa(input_password, input_otp, correct_otp):

    password_ok = verify_password(input_password)

    otp_ok = verify_otp(input_otp, correct_otp)

    if password_ok and otp_ok:

        print("Access granted!")

    else:

        print("Access denied!")


print("\n========== PART C: MFA ==========")

# Generate a new OTP for MFA tests
test_otp = f"{secrets.randbelow(1000000):06d}"

print("MFA test OTP:", test_otp)


# Test 1: Correct password and correct OTP
print("\nTest 1: Correct password and correct OTP")

check_mfa(
    "TestPass123!",
    test_otp,
    test_otp
)


# Test 2: Correct password and incorrect OTP
print("\nTest 2: Correct password and incorrect OTP")

check_mfa(
    "TestPass123!",
    "000000",
    test_otp
)


# Test 3: Incorrect password and correct OTP
print("\nTest 3: Incorrect password and correct OTP")

check_mfa(
    "WrongPassword",
    test_otp,
    test_otp
)


# END OF EXERCISE 02
 