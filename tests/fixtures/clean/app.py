"""A tiny, clean module used by the Skylos action tests."""


def greet(name):
    return "Hello, " + name


if __name__ == "__main__":
    print(greet("world"))
