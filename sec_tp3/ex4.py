# Exercise 04: Single Sign-On (SSO) and Identity Federation

import time
import uuid

 
TEST_USER = {"username": "student1", "password": "demo123"}

 
sessions = {}


def authenticate(username, password):
    """Authenticate the test user and return a short-lived session token."""
    if username == TEST_USER["username"] and password == TEST_USER["password"]:
        token = str(uuid.uuid4())
        sessions[token] = time.time() + 60  # Expires in 60 seconds
        print("IdP: authentication successful")
        return token

    print("IdP: authentication failed")
    return None


def check_session(token):
    """Return True only if the token exists and has not expired."""
    if not token or token not in sessions:
        return False

    if time.time() >= sessions[token]:
        del sessions[token]
        return False

    return True


def moodle(token):
    if check_session(token):
        print("Moodle: access granted")
    else:
        print("Moodle: access denied")


def library_portal(token):
    if check_session(token):
        print("Library Portal: access granted")
    else:
        print("Library Portal: access denied")


print("PART B: LOCAL SSO")
token = authenticate("student1", "demo123")

print("Using the same session for both services:")
moodle(token)
library_portal(token)

print("\nTesting a missing or invalid token:")
moodle(None)
library_portal("invalid-token")

print("\nTesting an expired token:")
expired_token = str(uuid.uuid4())
sessions[expired_token] = time.time() - 1
moodle(expired_token)


# Part C: Simulated federation between University A and University B.
TRUSTED_ISSUER = "University A IdP"
SERVICE_AUDIENCE = "University B Library"


def make_assertion(issuer, audience, expires_at):
    """Create a fictitious identity assertion for this classroom demo."""
    return {
        "user_id": "student1",
        "issuer": issuer,
        "audience": audience,
        "expires_at": expires_at
    }


def accept_assertion(assertion):
    """Accept only trusted, correctly addressed, current assertions."""
    if assertion["issuer"] != TRUSTED_ISSUER:
        print("Federation: denied (untrusted issuer)")
    elif assertion["audience"] != SERVICE_AUDIENCE:
        print("Federation: denied (incorrect audience)")
    elif time.time() >= assertion["expires_at"]:
        print("Federation: denied (assertion expired)")
    else:
        print(f"Federation: access granted to {assertion['user_id']}")


print("\nPART C: IDENTITY FEDERATION")

valid = make_assertion(
    TRUSTED_ISSUER, SERVICE_AUDIENCE, time.time() + 60
)
unknown_issuer = make_assertion(
    "Unknown IdP", SERVICE_AUDIENCE, time.time() + 60
)
wrong_audience = make_assertion(
    TRUSTED_ISSUER, "Another Service", time.time() + 60
)
expired = make_assertion(
    TRUSTED_ISSUER, SERVICE_AUDIENCE, time.time() - 1
)

print("Valid assertion:")
accept_assertion(valid)

print("Unknown issuer:")
accept_assertion(unknown_issuer)

print("Incorrect audience:")
accept_assertion(wrong_audience)

print("Expired assertion:")
accept_assertion(expired)