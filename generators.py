import random
import string


def generate_random_string(length=10):
    chars = string.ascii_lowercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def generate_user_data():
    return {
        "email": f"user_{generate_random_string()}@testmail.ru",
        "password": f"pass_{generate_random_string(8)}",
        "name": f"TestUser_{generate_random_string(6)}",
    }
