import socket
import struct
import cv2
import numpy as np

from shared.connection import Connection

HOST = "192.168.0.3"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((HOST, PORT))

conn = Connection(sock)

cv2.namedWindow("Remote Screen", cv2.WINDOW_NORMAL)

print("START SCREEN STREAM")

running = True

try:
    while running:

        # запрашиваем кадр
        conn.send({"type": "screen"})

        # читаем размер кадра
        raw_len = sock.recv(4)
        if not raw_len:
            break

        frame_size = struct.unpack(">L", raw_len)[0]

        # читаем сам кадр
        data = b""
        while len(data) < frame_size:
            packet = sock.recv(frame_size - len(data))
            if not packet:
                break
            data += packet

        # показываем изображение
        frame = np.frombuffer(data, dtype=np.uint8)
        img = cv2.imdecode(frame, cv2.IMREAD_COLOR)

        if img is not None:
            cv2.imshow("Remote Screen", img)

        # локальный выход
        if cv2.waitKey(1) == 27:
            running = False

except Exception as e:
    print("Error:", e)

finally:
    sock.close()
    cv2.destroyAllWindows() 