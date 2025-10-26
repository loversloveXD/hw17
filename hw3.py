# hw3.py
# A small object-oriented module for converting integers to Roman numerals
# and back. Valid range for integers: 1..3999

class RomanNumeral:
    """
    Represents an integer as a Roman numeral.
    Usage:
      rn = RomanNumeral(1994)
      print(str(rn))    # "MCMXCIV"
      print(int(rn))    # 1994
      rn.value = 58     # update value
      rn2 = RomanNumeral.from_roman("LVIII")  # create from roman string
    """

    _INT_TO_ROMAN = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]

    def __init__(self, value: int):
        self._value = None
        self._roman = None
        self.value = value  # uses property setter for validation and conversion

    @property
    def value(self) -> int:
        return self._value

    @value.setter
    def value(self, val: int):
        if not isinstance(val, int):
            raise TypeError("value must be int")
        if val < 1 or val > 3999:
            raise ValueError("value out of range (must be 1..3999)")
        self._value = val
        self._roman = self._to_roman(val)

    def _to_roman(self, num: int) -> str:
        parts = []
        remaining = num
        for val, sym in self._INT_TO_ROMAN:
            count, remaining = divmod(remaining, val)
            parts.append(sym * count)
            if remaining == 0:
                break
        return "".join(parts)

    def __str__(self) -> str:
        return self._roman

    def __int__(self) -> int:
        return self._value

    def __repr__(self) -> str:
        return f"RomanNumeral({self._value!r})"

    @classmethod
    def from_roman(cls, roman: str):
        """
        Parse a Roman numeral string and return a RomanNumeral instance.
        Accepts canonical Roman numerals in the standard form.
        """
        if not isinstance(roman, str) or not roman:
            raise TypeError("roman must be a non-empty string")
        s = roman.upper()
        idx = 0
        total = 0
        for val, sym in cls._INT_TO_ROMAN:
            while s.startswith(sym, idx):
                total += val
                idx += len(sym)
        if idx != len(s):
            raise ValueError("invalid or non-canonical Roman numeral")
        # Ensure canonical form (e.g. "IIII" is rejected)
        if cls(total)._to_roman(total) != s:
            raise ValueError("invalid or non-canonical Roman numeral")
        return cls(total)


# Example usage (commented out — remove comments to run):
# if __name__ == "__main__":
#     a = RomanNumeral(1994)
#     print(a)           # MCMXCIV
#     print(int(a))      # 1994
#     b = RomanNumeral.from_roman("XLII")
#     print(b.value)     # 42               + 