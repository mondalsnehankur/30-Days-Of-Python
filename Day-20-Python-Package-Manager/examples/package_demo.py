from mypackage import (
    add_numbers,
    subtract,
    multiply,
    division,
    remainder,
    power,
    greet_person,
)

def main():
    print("=== CUSTOM PACKAGE ===")
    print("add_numbers:", add_numbers(1, 2, 3, 5))
    print("subtract:", subtract(5, 3))
    print("multiply:", multiply(5, 3))
    print("division:", division(5, 3))
    print("remainder:", remainder(5, 3))
    print("power:", power(5, 3))
    print(greet_person("Snehankur", "Mondal"))

if __name__ == "__main__":
    main()
