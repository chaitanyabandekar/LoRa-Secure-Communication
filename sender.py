import serial
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

print("KEY:", key.decode())

ser = serial.Serial('/dev/serial0', 9600)

while True:
    msg = input("Enter message: ")
    encrypted = cipher.encrypt(msg.encode())
    ser.write(encrypted + b'\n')
    print("Sent:", encrypted)