import serial
import time

def send_to_hardware(score):
    try:
        arduino = serial.Serial('COM3', 9600)
        time.sleep(2)

        if score < 40:
            arduino.write(b'R')   # Red
        elif score < 75:
            arduino.write(b'Y')   # Yellow
        else:
            arduino.write(b'G')   # Green

        arduino.close()
    except:
        print("Hardware not connected.")