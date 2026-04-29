import serial
from cryptography.fernet import Fernet

key = input("Enter key: ").encode()
cipher = Fernet(key)

ser = serial.Serial('/dev/serial0', 9600)

while True:
    data = ser.readline().strip()
    try:
        decrypted = cipher.decrypt(data)
        print("Received:", decrypted.decode())
    except:
        print("Error")