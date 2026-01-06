def validate_password_strength(password: str):
    if len(password) < 6:
        return False
    return True
