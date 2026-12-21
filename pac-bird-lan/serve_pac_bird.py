from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import socket

HOST = "0.0.0.0"
PORT = 8000
ROOT_DIR = Path(__file__).resolve().parent / "Pac-Bird"


def get_local_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"


class PacBirdHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT_DIR), **kwargs)


def main() -> None:
    ROOT_DIR.mkdir(parents=True, exist_ok=True)
    local_ip = get_local_ip()
    server = ThreadingHTTPServer((HOST, PORT), PacBirdHandler)
    print(f"IP local: {local_ip} — servidor em {HOST}:{PORT}; Ctrl+C para parar.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
