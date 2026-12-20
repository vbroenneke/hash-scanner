import hashlib
known_hashes = {
    "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824": "Test flagged file (hello)",
}

filename = input('Enter filename: ')
try:

    with open(filename, 'rb') as f:
        data = f.read()
    file_hash = hashlib.sha256(data).hexdigest()
    print(file_hash)
    if file_hash in known_hashes:
        print(known_hashes[file_hash])
    else:
        print('Clean (no match found)')
except FileNotFoundError:
    print('File not found.')
