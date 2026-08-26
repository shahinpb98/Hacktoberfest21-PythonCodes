
import hmac
import re
import secrets
import smtplib
import string
from email.message import EmailMessage
from os import environ

smtp_username = environ.get('SMTP_USERNAME')
smtp_password = environ.get('SMTP_PASSWORD')
if not smtp_username or not smtp_password:
    print('Set SMTP_USERNAME and SMTP_PASSWORD environment variables before running.')
    raise SystemExit(1)

smtp_host = environ.get('SMTP_HOST', 'smtp.gmail.com')
smtp_port = int(environ.get('SMTP_PORT', '587'))

emailid = input("Enter your email: ")
if (any(character.isspace() for character in emailid) or
        not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', emailid)):
    print("Invalid email address.")
    raise SystemExit(1)

OTP = ''.join(secrets.choice(string.digits) for _ in range(6))
message = EmailMessage()
message['Subject'] = 'Your OTP'
message['From'] = smtp_username
message['To'] = emailid
message.set_content(OTP + " is your OTP")

with smtplib.SMTP(smtp_host, smtp_port) as smtp:
    smtp.starttls()
    smtp.login(smtp_username, smtp_password)
    smtp.send_message(message)

a = input("Enter Your OTP >>: ")
if hmac.compare_digest(a, OTP):
    print("Verified")
else:
    print("Please Check your OTP again")