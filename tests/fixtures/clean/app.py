"""A small, clean module used by the Skylos action tests."""


def greet(name):
    return "Hello, " + name + "!"


def main():
    print(greet("world"))


if __name__ == "__main__":
    main()
