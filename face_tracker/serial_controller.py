import serial
import time

class SerialController:
    def __init__(self, port='COM12', baudrate=9600, cooldown=0.3):
        self.port = port
        self.baudrate = baudrate
        self.cooldown = cooldown  # seconds between sends
        self.ser = None
        self.last_command = None
        self.last_send_time = 0
        try:
            self.ser = serial.Serial(self.port, self.baudrate, timeout=1)
            time.sleep(2)  # Wait for Arduino reset
        except Exception as e:
            print(f"Serial error: {e}")
            self.ser = None

    def send_command(self, command):
        now = time.time()
        if (
            self.ser and 
            command in ['LEFT', 'RIGHT', 'UP', 'DOWN', 'STILL'] and
            command != self.last_command and
            (now - self.last_send_time) > self.cooldown
        ):
            msg = command + '\n'
            try:
                self.ser.write(msg.encode('utf-8'))
                self.last_command = command
                self.last_send_time = now
                print(f"Sent to Arduino: {command}")
            except Exception as e:
                print(f"Failed to send serial command: {e}")
    def reset(self):
        self.last_command = None
    def close(self):
        if self.ser:
            self.ser.close()
            self.ser = None
