# Find the MD5 hashes in hexidecimal that starts with at least five zeros
import hashlib
input = "bgvyzdsv"
start_number = 0
input_string = input+str(start_number)
starting_hex = hashlib.md5(input_string.encode()) # Encode input into byte sequence
starting_hex = starting_hex.hexdigest() # Convert into MD5 hash as a hexadecimal string
hex_left = starting_hex[0:5]
while hex_left != "00000":
    start_number += 1
    input_string = input + str(start_number)
    hex_eval = hashlib.md5(input_string.encode())
    hex_eval = hex_eval.hexdigest()
    hex_left = hex_eval[0:5]
print(start_number)
# Now find with 6 leading zeros
hex_left = starting_hex[0:6]
start_number = 0
while hex_left != "000000":
    start_number += 1
    input_string = input + str(start_number)
    hex_eval = hashlib.md5(input_string.encode())
    hex_eval = hex_eval.hexdigest()
    hex_left = hex_eval[0:6]
print(start_number)