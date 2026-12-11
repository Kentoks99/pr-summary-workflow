from decimal import Decimal, InvalidOperation


def main():
    try:
        first = Decimal(input("First number: "))
        second = Decimal(input("Second number: "))
        if not first.is_finite() or not second.is_finite():
            raise InvalidOperation
    except InvalidOperation:
        print("Please enter valid numbers.")
        return

    print(f"Sum: {first + second}")


if __name__ == "__main__":
    main()
