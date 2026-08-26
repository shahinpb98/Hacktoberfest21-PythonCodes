import hashlib
import sys

charsDict = {i: chr(i+65) for i in range(0, 26)}


def validate_text(text):
    for character in text:
        if not (character.isascii() and
                (character.isalpha() or character.isdigit())):
            raise ValueError(f"Unsupported character: {character!r}")


def encrypt(plainText, K):
    validate_text(plainText)
    cipherText = ''
    for i in plainText:
        if i.isnumeric():
            cipherText += i
            continue
        letterIndex = ord(i.upper()) - 65
        tempkey = (letterIndex + K) % 26
        if i.islower():
            cipherText += charsDict[tempkey].lower()
        else:
            cipherText += charsDict[tempkey]
    return cipherText


def decrypt(cipherText, K):
    validate_text(cipherText)
    plainText = ''
    for i in cipherText:
        if i.isnumeric():
            plainText += i
            continue
        letterIndex = ord(i.upper()) - 65
        tempkey = (letterIndex - K) % 26
        if i.islower():
            plainText += charsDict[tempkey].lower()
        else:
            plainText += charsDict[tempkey]
    return plainText


def verify(M, K):
    recv = decrypt(M, K)

    parts = recv.split("xx")
    if len(parts) != 2:
        raise ValueError("The message must not contain the 'xx' separator.")
    msgR, shaRecv = parts
    shaC = hashlib.sha256(msgR.encode()).hexdigest()

    print("\nSHA256 Calculated :", shaC)
    print("SHA256 Recieved :", shaRecv)
    if shaRecv == shaC:
        print(f"\nHence,\nMessage {msgR} Is Not Corrupted")
    else:
        print(f"\nHence,\nMessage {msgR} Is Corrupted")


msg = input("Enter Message :: ").replace(" ", "")
while True:
    try:
        key = int(input("Enter The Key :: "))
        break
    except ValueError:
        print("Please enter a valid integer key.")

try:
    sha = hashlib.sha256(msg.encode()).hexdigest()
    send = encrypt(msg + "xx" + sha, key)
    verify(send, key)
except ValueError as error:
    print(f"Error: {error}", file=sys.stderr)
    sys.exit(1)
