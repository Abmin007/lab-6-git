import sys
from wishes import wish


def greet(name, hobby=""):
    name = name.strip() or "друг"
    return f"{name}, с днём рождения! {wish(hobby)}"


if __name__ == "__main__":
    name, hobby = (sys.argv[1:] + ["", ""])[:2]
    print(greet(name, hobby))
