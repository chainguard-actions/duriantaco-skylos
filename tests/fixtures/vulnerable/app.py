"""Deliberately insecure module used by the Skylos action gate tests."""
import os
import subprocess


def run_command():
    cmd = input("command: ")
    subprocess.call(cmd, shell=True)
    os.system(cmd)


def evaluate():
    expr = input("expr: ")
    return eval(expr)


def main():
    run_command()
    print(evaluate())


if __name__ == "__main__":
    main()
