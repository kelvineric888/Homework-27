import random
import string

lowercase_letters = string.ascii_lowercase
uppercase_letters = string.ascii_uppercase
digits = string.digits
all_characters = lowercase_letters + uppercase_letters + digits

password_length = 12

password_pool = [random.choice(all_characters) for _ in range(password_length)]

random.shuffle(password_pool)

final_password = "".join(password_pool)

print("Generated Random Password:", final_password)
