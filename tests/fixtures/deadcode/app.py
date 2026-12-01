"""Module with obviously unused code used by the Skylos action tests."""
import os
import json


def used_helper(value):
    return value * 2


def never_called_function(x):
    return x + 42


def another_unused_function():
    return "nobody calls me"


class UnusedClass:
    def unused_method(self):
        return 1


def main():
    print(used_helper(3))


if __name__ == "__main__":
    main()
