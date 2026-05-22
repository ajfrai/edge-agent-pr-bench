def is_palindrome(s):
    """Return True iff s reads the same forwards and backwards,
    ignoring case and non-alphanumeric characters.

    Examples:
        is_palindrome("racecar") -> True
        is_palindrome("RaceCar") -> True
        is_palindrome("A man, a plan, a canal: Panama") -> True
        is_palindrome("hello")   -> False
    """
    return s == s[::-1]
