def find_factors(n: int) -> list[int]:
    """
    Return a list of all positive factors of n.
    """
    factors = []
    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)
    return factors


def main() -> None:
    """
    Ask the user for a number and print all its factors.
    """
    try:
        user_input = input("Enter a positive integer: ")
        n = int(user_input)

        if n <= 0:
            print("Please enter a positive integer greater than 0.")
            return

        factors = find_factors(n)
        print(f"Factors of {n} are: {factors}")

    except ValueError:
        print("Invalid input. Please enter a valid integer.")


if __name__ == "__main__":
    main()



