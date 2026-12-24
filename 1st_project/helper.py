class NumberConverter:
    SYSTEMS = {
        "binary": 2,
        "octal": 8,
        "decimal": 10,
        "hexadecimal": 16
    }
    DIGITS = "0123456789ABCDEF"

    def __init__(self, number, source, target):
        self.number = number.strip().upper()
        self.source = source.lower()
        self.target = target.lower()

        if self.source not in self.SYSTEMS or self.target not in self.SYSTEMS:
            raise ValueError("Invalid number system!")

        self.source_base = self.SYSTEMS[self.source]
        self.target_base = self.SYSTEMS[self.target]

    def to_decimal(self):
        digits = self.number.lstrip("+-")

        if not digits or any(char not in self.DIGITS[:self.source_base] for char in digits):
            raise ValueError("Invalid number for the selected source system!")

        return int(self.number, self.source_base)

    def from_decimal(self, value):
        if value == 0:
            return "0"

        sign = "-" if value < 0 else ""
        value = abs(value)
        result = []

        while value > 0:
            value, remainder = divmod(value, self.target_base)
            result.append(self.DIGITS[remainder])

        return sign + "".join(result[::-1])

    def convert(self):
        decimal_value = self.to_decimal()
        return self.from_decimal(decimal_value)


def main():
    try:
        source, target = input(
            "Enter source and destination systems: "
        ).lower().split()

        number = input("Enter your number: ")

        converter = NumberConverter(number, source, target)

        print("Result:", converter.convert())

    except ValueError as error:
        print("ERROR:", error)


if __name__ == "__main__":
    main()