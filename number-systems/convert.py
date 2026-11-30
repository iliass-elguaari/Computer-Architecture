"""Base conversions and n-bit 2's complement, the same way I do them by hand.

Whole part: keep dividing by 2, the remainders read bottom-up are the bits.
Fraction part: keep multiplying by 2, the whole parts read top-down are the bits.
Hex and octal: group the bits in 4s or 3s starting from the point.
"""

HEX_DIGITS = "0123456789ABCDEF"


def to_binary(value, max_fraction_bits=12):
    """45.625 -> '101101.101'. Stops after max_fraction_bits if the fraction never ends."""
    whole = int(value)
    fraction = value - whole

    bits = ""
    while whole > 0:
        bits = str(whole % 2) + bits  # remainder goes on the left (read bottom-up)
        whole //= 2
    bits = bits or "0"

    if fraction == 0:
        return bits

    frac_bits = ""
    while fraction > 0 and len(frac_bits) < max_fraction_bits:
        fraction *= 2
        bit = int(fraction)  # the whole part is the next bit (read top-down)
        frac_bits += str(bit)
        fraction -= bit
    return bits + "." + frac_bits


def binary_to_decimal(bits):
    """'110110.1' -> 54.5 (add up the powers of 2, 2^-1 = 0.5 after the point)."""
    whole, _, frac = bits.partition(".")
    total = 0.0
    for i, b in enumerate(reversed(whole)):
        total += int(b) * 2 ** i
    for i, b in enumerate(frac, start=1):
        total += int(b) * 2 ** -i
    return total


def _group(bits, size):
    whole, _, frac = bits.partition(".")
    whole = whole.zfill(-(-len(whole) // size) * size)  # pad on the left
    if frac:
        frac = frac.ljust(-(-len(frac) // size) * size, "0")  # pad on the right
    digits = [HEX_DIGITS[int(whole[i:i + size], 2)] for i in range(0, len(whole), size)]
    out = "".join(digits).lstrip("0") or "0"
    if frac:
        out += "." + "".join(HEX_DIGITS[int(frac[i:i + size], 2)] for i in range(0, len(frac), size))
    return out


def binary_to_hex(bits):
    """Groups of 4 from the point: '101101.101' -> '2D.A'."""
    return _group(bits, 4)


def binary_to_octal(bits):
    """Groups of 3 from the point: '101101.101' -> '55.5'."""
    return _group(bits, 3)


def hex_to_binary(hex_text):
    """Each hex digit becomes 4 bits: '2F' -> '101111'."""
    return "".join(format(HEX_DIGITS.index(d), "04b") for d in hex_text.upper()).lstrip("0") or "0"


def to_twos_complement(value, n):
    """n-bit 2's complement of an integer. Negative: flip the bits of |value| and add 1."""
    low, high = -(2 ** (n - 1)), 2 ** (n - 1) - 1
    if not low <= value <= high:
        raise ValueError(f"{value} doesn't fit in {n} bits (range {low} to {high})")
    if value >= 0:
        return format(value, f"0{n}b")
    positive = format(-value, f"0{n}b")
    flipped = "".join("1" if b == "0" else "0" for b in positive)
    return format(int(flipped, 2) + 1, f"0{n}b")[-n:]


def from_twos_complement(bits):
    """The MSB is worth -2^(n-1), the rest are normal: '1011011' -> -64+16+8+2+1 = -37."""
    n = len(bits)
    return -int(bits[0]) * 2 ** (n - 1) + int(bits[1:] or "0", 2)


def add_twos_complement(a_bits, b_bits):
    """Adds two n-bit numbers, drops the carry out, and checks for overflow.

    Overflow = two positives give a negative, or two negatives give a positive.
    (Same thing as: carry into the sign bit != carry out of the sign bit.)
    Returns (result_bits, overflow).
    """
    n = len(a_bits)
    total = int(a_bits, 2) + int(b_bits, 2)
    result = format(total % 2 ** n, f"0{n}b")  # carry out is thrown away
    same_sign = a_bits[0] == b_bits[0]
    overflow = same_sign and result[0] != a_bits[0]
    return result, overflow


def subtract_twos_complement(a_bits, b_bits):
    """A - B = A + (2's complement of B)."""
    n = len(b_bits)
    negated = format((2 ** n - int(b_bits, 2)) % 2 ** n, f"0{n}b")
    return add_twos_complement(a_bits, negated)
