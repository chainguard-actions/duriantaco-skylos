"""Deliberately insecure module used by the Skylos action tests."""
import os
import pickle
import subprocess
import sqlite3


def run_user_code():
    user_input = input("code: ")
    return eval(user_input)


def run_command():
    cmd = input("cmd: ")
    os.system("ls " + cmd)
    subprocess.call(cmd, shell=True)


def load_blob():
    data = input("blob: ")
    return pickle.loads(data.encode())


def find_user():
    name = input("name: ")
    conn = sqlite3.connect("db.sqlite")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")
    return cur.fetchall()


if __name__ == "__main__":
    run_user_code()
    run_command()
    load_blob()
    find_user()
