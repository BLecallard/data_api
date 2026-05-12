import string

BASE62 = string.digits + string.ascii_uppercase + string.ascii_lowercase

def encode_base62(num):
    if num == 0:
        return BASE62[0]

    base = len(BASE62)
    encoded = []

    while num > 0:
        num, rem = divmod(num, base)
        encoded.append(BASE62[rem])

    return ''.join(reversed(encoded))

def generate_id(counter,prefix=None, length=6):
    encoded = encode_base62(counter)
    encoded = encoded.rjust(length, '0')
    if prefix:
        encoded = prefix + encoded
    return encoded