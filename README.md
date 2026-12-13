# Login System

A command line login system in Python. Passwords are never stored in plaintext; each user gets a random salt, and the password is hashed with hashlib.scrypt before the username, salt, and hash are saved
## Files
- login.py, register and log in (writes user.txt)
- guard.py, authenticated task manager (reads user.txt, writes tasks.txt)

## Usage
python3 login.py
python3 guard.py

user.txt must exist before running guard.py (login.py creates it)
## Known limits
- all users share one tasks.txt
- no login throttling
- tasks.txt must exist before the first task is added
