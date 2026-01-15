import socket, json

class EventBus:
    HOST = "127.0.0.1"
    PORT = 5055

    @staticmethod
    def emit(event):
        s = socket.socket()
        s.connect((EventBus.HOST, EventBus.PORT))
        s.send(json.dumps(event).encode())
        s.close()
