from utils.caesar import decrypt, encrypt
from utils.hashing import sha256_hex


def verify(M, K):
    recv = decrypt(M, K)

    msgR, shaRecv = recv.split("xx")
    shaC = sha256_hex(msgR)

    print("\nSHA256 Calculated :", shaC)
    print("SHA256 Recieved :", shaRecv)
    if shaRecv == shaC:
        print(f"\nHence,\nMessage {msgR} Is Not Corrupted")
    else:
        print(f"\nHence,\nMessage {msgR} Is Corrupted")


msg = input("Enter Message :: ").replace(" ", "")
key = int(input("Enter The Key :: "))
sha = sha256_hex(msg)
send = encrypt(msg + "xx" + sha, key)
verify(send, key)
