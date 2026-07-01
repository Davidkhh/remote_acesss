from shared.protocol import encode, decode


class Connection:
    def __init__(self, sock):
        self.sock = sock
        self.buffer = ""

    def send(self, message):
        self.sock.sendall(encode(message))

    def receive(self):
        while "\n" not in self.buffer:
            data = self.sock.recv(4096)

            if not data:
                return None

            self.buffer += data.decode("utf-8")

        line, self.buffer = self.buffer.split("\n", 1)

        if not line:
            return None

        return decode(line)