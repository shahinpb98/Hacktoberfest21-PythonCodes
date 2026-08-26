
# Run "pip install pyqrcode" or "pip3 install pyqrcode" before running this program
import sys

try:
    import pyqrcode
except ImportError:
    print("Install the dependency with: pip install pyqrcode", file=sys.stderr)
    sys.exit(1)

data = input("Enter the text or link to generate QR code: ")
if not data.strip():
    print("Please enter non-empty text or a link.", file=sys.stderr)
    sys.exit(1)

# Using pyqrcode.create() to create a qr code of the input data 
qr = pyqrcode.create(data)

# Using .svg method to save the qr code as SVG file of provided name & scale 
try:
    qr.svg('qr_code.svg', scale = 8)
except OSError as error:
    print(f"Could not write qr_code.svg: {error}", file=sys.stderr)
    sys.exit(1)

# Run "python3 <filename.py>" to execute the program
# The program will generate a QR code of the input in the same directory