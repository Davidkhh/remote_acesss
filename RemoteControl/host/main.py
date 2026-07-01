import socket
import time
import struct
import pyautogui
import mss
import numpy as np
import cv2

from shared.connection import Connection

HOST = "0.0.0.0"
PORT = 5000

def capture_screen():
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        img = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return frame

def encode_frame(frame):
    _, buffer = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 60])
    return buffer.tobytes()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Host запущен на порту", PORT)

while True:
    sock, addr = server.accept()
    print("Подключился:", addr)

    conn = Connection(sock)

    try:
        while True:
            msg = conn.receive()

            if msg is None:
                break

            t = msg.get("type")

            # команды управления
            if t == "mouse_move":
                pyautogui.moveTo(msg["x"], msg["y"])

            elif t == "click":
                pyautogui.click()

            elif t == "keyboard":
                pyautogui.press(msg["key"])

            # 🔥 STREAM SCREEN
            elif t == "screen":
                frame = capture_screen()
                jpg = encode_frame(frame)

                # сначала отправляем длину
                conn.sock.sendall(struct.pack(">L", len(jpg)))
                # потом сами данные
                conn.sock.sendall(jpg)

    except Exception as e:
        print("Ошибка:", e)

    finally:
        sock.close()