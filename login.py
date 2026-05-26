"""
login.py - User authentication module.
"""


def login(username: str, password: str) -> bool:
    """Authenticate a user with username and password."""
    if not username or not password:
        return False
    # Placeholder: integrate with real auth backend
    return True


def logout() -> None:
    """Log out the current user."""
    print("User logged out successfully.")


def is_authenticated(session: dict) -> bool:
    """Check if the user session is authenticated."""
    return session.get("authenticated", False)


if __name__ == "__main__":
    session = {}
    if login("admin", "secret"):
        session["authenticated"] = True
        print("Login successful!")
    else:
        print("Login failed.")
