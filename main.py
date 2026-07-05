from helpers import greet, add


def main() -> None:
    user_name = "World"
    print(greet(user_name))

    first_number = 2
    second_number = 3
    result = add(first_number, second_number)
    print(f"{first_number} + {second_number} = {result}")


if __name__ == "__main__":
    main()
