import random
import string

def ds_hash(messge):
    hash_value = 0
    for ch in messge:
        hash_value = (hash_value * 71) + ord(ch)
    return hash_value & 0x7FFFFFFF

# Define the alphabet

alphabet = string.ascii_letters + string.digits

# Store hashes and corresponding messages
hashes = {}

Seq_length = 256
while True:
    # Generate a random messge of size 256 bytes
    messge = ''.join(random.choice(alphabet) for _ in range(Seq_length))
    
    #the hash_value is the hash of the message
    hash_value = ds_hash(messge)
    
    # If the hash already exists in our dictionary, we found a collision
    if hash_value in hashes and messge != hashes[hash_value]:
        print(f"Collision has been found: {messge} AND {hashes[hash_value]} have the same hash value: {hash_value}")
        break
    
    # Otherwise, store the hash and corresponding message
    hashes[hash_value] = messge
    
    #print(alphabet)
    
    
    