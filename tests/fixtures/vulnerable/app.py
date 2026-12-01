"""Intentionally insecure module used by the Skylos action tests."""
import pickle
import subprocess
import sys


def run_command(user_input):
    return subprocess.call("echo " + user_input, shell=True)


def evaluate(expr):
    return eval(expr)


def load(blob):
    return pickle.loads(blob)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "x"
    run_command(arg)
    evaluate(arg)
    load(arg.encode())


if __name__ == "__main__":
    main()
