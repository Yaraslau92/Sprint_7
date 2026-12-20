import uuid


def generate_login():
    return f"test_courier_{uuid.uuid4().hex[:8]}"