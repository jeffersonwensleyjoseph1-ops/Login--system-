import hashlib
import os
def fingerprint(text, salt):
    return hashlib.scrypt(text.encode(), salt=salt.encode(), n=2**14, r=8, p=1).hex()
def login():
    name = input("username: ")
    password = input("password: ")
    f = open("user.txt", "r")
    lines = f.readlines()
    f.close()
    for line in lines:
        stored = line.strip().split(":")
        if stored[0] == name and stored[2] == fingerprint(password, stored[1]):
            return name
    return None
def tasks(tasks_file):
    while True:
        print("1 add 2 list 3 quit")
        c = input("choice: ")
        if c == "1":
            t = input("task: ")
            f = open(tasks_file, "a")
            f.write(t + "\n")
            f.close()
        elif c == "2":
            f = open(tasks_file, "r")
            for i, t in enumerate(f.readlines(), 1):
                print(i, t.strip())
            f.close()
        elif c == "3":
            break


def main():
	user = login()
	if user is None:
		print("login failed")
		return
	tasks_file = "tasks_" + user + ".txt"
	if not os.path.exists(tasks_file):
		open(tasks_file, "w").close()
	tasks(tasks_file)

main()
