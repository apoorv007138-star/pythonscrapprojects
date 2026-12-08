"""Convert temperatures between Celsius and Fahrenheit."""


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    value = float(input("Temperature in Celsius: "))
    print(f"{value:.1f} C = {celsius_to_fahrenheit(value):.1f} F")
