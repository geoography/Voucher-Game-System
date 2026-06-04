import random
import string

voucher_database = {}

def generate_random_part(length=8):
    characters = string.ascii_uppercase + string.digits
    return ''.join(
        random.choice(characters)
        for _ in range(length)
    )


def calculate_checksum(text):
    total = sum(
        ord(char)
        for char in text
    )
    return total % 10


def generate_voucher():
    random_part = generate_random_part()
    first = random_part[:4]
    second = random_part[4:]
    base_code = ("GM-" + first + "-" + second    )
    checksum = calculate_checksum(base_code)

    final_code = (base_code + "-" + str(checksum))
    voucher_database[final_code] = {"used": False}

    return final_code


def validate_voucher(code):
    if code not in voucher_database:
        return ("Voucher tidak ditemukan / palsu")

    if voucher_database[code]["used"]:
        return ("Voucher sudah digunakan")

    try:
        base_code, checksum_str = (code.rsplit("-", 1))
    except ValueError:
        return ("Format voucher salah")

    try:
        checksum_val = int(checksum_str)
    except ValueError:
        return ("Format checksum tidak valid")

    calculated = calculate_checksum(base_code)

    if calculated != checksum_val:
        return ("Checksum tidak valid")

    voucher_database[code]["used"] = True

    return ("Voucher VALID dan berhasil digunakan")