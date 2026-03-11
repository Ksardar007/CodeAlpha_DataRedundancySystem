import re

def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)


def validate_data(name, email):

    if not name or not email:
        return False

    if not validate_email(email):
        return False

    return True