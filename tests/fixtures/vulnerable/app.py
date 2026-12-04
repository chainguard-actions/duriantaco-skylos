import os
import pickle
import sqlite3
import subprocess


def run_command(user_input):
    os.system("echo " + user_input)
    subprocess.call(user_input, shell=True)


def evaluate(user_input):
    return eval(user_input)


def load(data):
    return pickle.loads(data)


def query(name):
    conn = sqlite3.connect("db.sqlite")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")
    return cur.fetchall()


if __name__ == "__main__":
    value = input()
    run_command(value)
    print(evaluate(value))
    print(load(value.encode()))
    print(query(value))
