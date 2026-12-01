from pwdlib import PasswordHash
hasher= PasswordHash.recommended()
password= "abc123"
hashed_pass= hasher.hash(password)
print(hashed_pass)
#now for verification
verification= hasher.verify("abc123123", hashed_pass)
print(verification)
