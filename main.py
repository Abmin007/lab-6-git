import sys
from wishes import wish


def greet(name, hobby=""):
    name = name.strip() or "друг"
    return f"{name}, с днём рождения! {wish(hobby)}"


if __name__ == "__main__":
    print(greet(*sys.argv[1:3]) if sys.argv[1:] else greet(""))
