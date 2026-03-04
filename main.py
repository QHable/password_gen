import random
import string

def generate_password_by_chars(special, num, lower, upper):
    password = list()
    for i in range(special):
        password.append(random.choice(string.punctuation))

    for i in range(num):
        password.append(random.choice(string.digits))

    for i in range(upper):
        password.append(random.choice(string.ascii_uppercase))

    for i in range(lower):
        password.append(random.choice(string.ascii_lowercase))

    random.shuffle(password)
    final = ''.join(password)
    return final


def generate_password_by_length(length):
    if length % 4 == 0:
        chars = int(length / 4)
        password = generate_password_by_chars(chars, chars, chars, chars)
    else:
        chars = int(length // 4)
        extra = int(length % 4)
        password = generate_password_by_chars(chars, chars, chars, chars + extra)
    return password




