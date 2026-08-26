
import os
import math
import random
import smtplib
import sys

digits="0123456789"
OTP=""
for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp = OTP + " is your OTP"
msg= otp
sender_email = os.environ.get("OTP_SENDER_EMAIL")
sender_password = os.environ.get("OTP_SENDER_PASSWORD")
if not sender_email or not sender_password:
    print(
        "Set OTP_SENDER_EMAIL and OTP_SENDER_PASSWORD environment variables.",
        file=sys.stderr)
    sys.exit(1)

emailid = input("Enter your email: ")
smtp = None
try:
    smtp = smtplib.SMTP('smtp.gmail.com', 587)
    smtp.starttls()
    smtp.login(sender_email, sender_password)
    smtp.sendmail(sender_email,emailid,msg)
except (smtplib.SMTPException, OSError) as error:
    print(f"Could not send the OTP email: {error}", file=sys.stderr)
    sys.exit(1)
finally:
    if smtp is not None:
        smtp.close()

a = input("Enter Your OTP >>: ")
if a.strip() == OTP:
    print("Verified")
else:
    print("Please Check your OTP again")