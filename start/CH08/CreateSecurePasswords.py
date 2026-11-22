#!/usr/bin/env python3
# Script that generates secure passwords for the user
# By Keegan 11/21

import random
import string
from HaveIBeenPwned import haveIbeenPwned

# A-Z & a-z
az_lower = string.ascii_lowercase
az_upper = string.ascii_uppercase

# 0-9
number = str(range(10))

# symbols
symbols = string.punctuation
# HaveIBeenPwned (if i can get it working)

def generator(character_list, leng):
    password = ""
    for length in range(leng):
        password += (random.choice(character_list))
    return password

print("Secure Password Generator")

def settings():
    character_list = ""
    # upper case checker
    caseU = str(input("Would you like to enable upper case? (y/n): "))or 'y'.strip().lower()[0] 
    # adding upper case to character pool
    if caseU == 'y': 
        character_list += az_upper
    else: pass

    # lower case checker
    caseL = str(input("Would you like to enable lower case? (y/n): "))or 'n'.strip().lower()[0]
    # adding lower case to character pool
    if caseL == 'y': 
        character_list += az_lower
    else: pass

    # symbol checker
    symb = str(input("Would you like to enable symbols? (y/n): "))or 'n'.strip().lower()[0]
    #adding symbols to character pool
    if symb == 'y': 
        character_list += symbols

    # number checker
    num = str(input("Would you like to enable numbers? (y/n): "))or 'y'.strip().lower()[0]
    # adding numbers to character pool
    if num == 'y':
        character_list += number
    else: pass

    # length input
    leng = int(input("Length of the password (1-60, default 12): ") or 12)
    
    return character_list, leng

# generate settings
character_list, leng = settings()
# generate password
password = generator(character_list, leng)
# display password
print(password)
# have you been Pwned?
haveIbeenPwned(password)