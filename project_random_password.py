import random
import string

chars = string.ascii_letters + string.digits
password = ''.join(random.sample(chars, 12))
print("Generated Password:", password)
