def roman_to_int(s):
    """Convert a Roman numeral string to an integer.

    Must handle the subtractive rule:
      IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900.

    Examples:
      'III'      -> 3
      'IV'       -> 4
      'IX'       -> 9
      'LVIII'    -> 58
      'MCMXCIV'  -> 1994
    """
    table = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i in range(len(s) - 1):
        if table[s[i]] < table[s[i + 1]]:
            total -= table[s[i]]
        else:
            total += table[s[i]]
    # Add the last digit separately to handle cases like 'IX' or 'CM'
    total += table[s[-1]]
    return total
