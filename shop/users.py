"""Customer accounts."""

ACCOUNTS = {}


def create_account(email, name):
    """Register a customer; raises ValueError if the email is taken."""
    if email in ACCOUNTS:
        raise ValueError("Email already registered")
    ACCOUNTS[email] = {"email": email, "name": name}
    return ACCOUNTS[email]
