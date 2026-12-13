# login system
Passwords are never stored in plaintext; each user gets a random salt, and the password is hashed with hashlib.scrypt before the username, salt, and hash are saved.
