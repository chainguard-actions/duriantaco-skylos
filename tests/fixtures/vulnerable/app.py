"""Intentionally insecure module used by the Skylos action tests."""
import os
import pickle
import subprocess


def run_command(user_input):
    os.system("echo " + user_input)
    subprocess.call("ls " + user_input, shell=True)


def evaluate(user_input):
    return eval(user_input)


def load(data):
    return pickle.loads(data)


def main():
    value = input("cmd: ")
    run_command(value)
    print(evaluate(value))
    print(load(value.encode()))


if __name__ == "__main__":
    main()
