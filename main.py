from pwdlib import PasswordHash
hasher= PasswordHash.recommended()
password= "abc123123"
hashed_pass= hasher.hash(password)
print(hashed_pass)