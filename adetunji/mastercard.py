import secrets


def luhn_checksum(digits):
    """Return the Luhn checksum digit for the provided sequence of digits.

    `digits` may be an iterable of int digits or a string of digits and should
    represent the number excluding the final checksum digit.
    """
    # normalize to list of ints
    digits = [int(d) for d in digits]
    # Luhn algorithm: starting from the right, double every second digit
    # (i.e. even indexes from the right). We'll process from right to left.
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]
    checksum = sum(odd_digits)
    for d in even_digits:
        checksum += sum(divmod(d * 2, 10))  # sum of digits of (d*2)
    # checksum digit that makes total % 10 == 0
    return (10 - (checksum % 10)) % 10


def generate_fake_mastercard():
    """Generate a 16-digit Mastercard-like number (prefix 51-55) that passes Luhn.

    Note: This generates plausible test card numbers only. Do not use for any
    real payments or production purposes.
    """
    # Mastercard numbers start with 51 through 55 (for this simple generator)
    prefix = str(51 + secrets.randbelow(5))  # yields 51..55
    # generate the next 13 digits (we'll add checksum as the 16th)
    body = [secrets.randbelow(10) for _ in range(13)]
    partial = prefix + ''.join(map(str, body))  # 15 digits
    check = luhn_checksum(partial)
    return partial + str(check)


if __name__ == '__main__':
    print(generate_fake_mastercard())
