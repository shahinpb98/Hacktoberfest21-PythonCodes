"""Demonstrate a Caesar cipher."""

from utils.caesar import encrypt


text = input("Enter Input :" )
s = 4
print ("Text  : " + text)
print ("Shift : " + str(s))
print ("Cipher: " + encrypt(text,s))
