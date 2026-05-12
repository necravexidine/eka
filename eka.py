import random
import string


def generate_password(length=12):
    fixed_part = "viiru"
    if length < len(fixed_part):
        raise ValueError(f"Length must be at least {len(fixed_part)}.")

    pool = string.ascii_letters + string.digits
    extra_chars = [random.choice(pool) for _ in range(length - len(fixed_part))]
    password_chars = list(fixed_part) + extra_chars
    random.shuffle(password_chars)
    return "".join(password_chars)


if __name__ == "__main__":
    print(generate_password())
