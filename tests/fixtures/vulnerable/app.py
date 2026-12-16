"""Deliberately insecure module used by the Skylos action tests."""
import sqlite3
import subprocess


def run_command(user_input):
    return subprocess.call("echo " + user_input, shell=True)


def evaluate(expr):
    return eval(expr)


def find_user(name):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE name = '{name}'")
    return cur.fetchall()


if __name__ == "__main__":
    data = input()
    run_command(data)
    evaluate(data)
    find_user(data)
