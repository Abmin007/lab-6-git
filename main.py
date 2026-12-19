import sys

def greet(name):
    name = name.strip() or "друг"
    return f"{name}, с днём рождения!"


if __name__ == "__main__":
    print(greet(sys.argv[1] if len(sys.argv) > 1 else "друг"))
