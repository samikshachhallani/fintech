def login(username, password):
    return bool(username and password)

def authorize(role, required_role):
    return role == required_role
