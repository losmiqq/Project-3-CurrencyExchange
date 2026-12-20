from http.server import HTTPServer
from controller import LosmiqServer

HOST = "0.0.0.0"
PORT = 9999

server=HTTPServer((HOST, PORT), LosmiqServer)

if __name__ == "__main__":
    print("Server is running...")
    server.serve_forever()
    server.server_close()
    print("Server is closed now (")


