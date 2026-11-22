#!/usr/bin/env python3
# Script that checks passwords agains haveibeenpwned.com API
# https://haveibeenpwned.com/API/v3#PwnedPasswords
# By Keegan 11/18

import hashlib
import requests

def haveIbeenPwned(password):
    # SHA1 hex digest for some input string
    def SHA1(msg: str) -> str:
        return hashlib.sha1(msg.encode()).hexdigest().upper()

    # password = input("What is your password? ") or "qwerty"
    full_hash = SHA1(password)
    first_5, tail = full_hash[:5], full_hash[5:]

    url = f"https://api.pwnedpasswords.com/range/{first_5}"
    response = requests.get(url)

    if response.status_code == 200:
        hashes = response.text.splitlines()

        for line in hashes:
            hash_suffix, count = line.split(":")
            if hash_suffix == tail:
                print(f"Pwned! Found {count} times.")
                break
        else:
            print("Safe! Password not found in breaches")
    else:
        print(f"API Error: {response.status_code}")

if __name__ == "__main__":
    password = input("What is your password? ")
    haveIbeenPwned(password)