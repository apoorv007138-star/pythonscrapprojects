"""Convert a number of seconds into hours, minutes, and seconds."""

try:
    total_seconds = int(input("Enter seconds: "))
    if total_seconds < 0:
        raise ValueError
except ValueError:
    print("Please enter a non-negative whole number.")
else:
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    print(f"{hours} hour(s), {minutes} minute(s), {seconds} second(s)")
