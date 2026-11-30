#!/usr/bin/env python3
"""Tunnel Flip two-device server. No packages needed, only Python 3.

    python3 server.py          (optional: python3 server.py 9000)

Serves the game and relays messages between the runner's screen and the dropper's device:
  GET  /events/host   stream for the runner's game   (receives: drop, peers)
  GET  /events/drop   stream for dropper devices     (receives: state, peers)
  POST /drop?n=3      dropper asks for a block in sector 3
  POST /state         runner's game publishes a snapshot for droppers to draw
"""
import json, os, queue, socket, sys, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
lock = threading.Lock()
listeners = {"host": [], "drop": []}
OTHER = {"host": "drop", "drop": "host"}


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


IP = lan_ip()


def send(channel, event, data):
    with lock:
        targets = list(listeners[channel])
    for q in targets:
        try:
            q.put_nowait((event, data))
        except queue.Full:
            pass  # a stalled device just misses a message


class Handler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, *args):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def reply(self, obj):
        body = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/info":
            with lock:
                counts = {k: len(v) for k, v in listeners.items()}
            return self.reply({"tunnelFlip": True, "ip": IP, "port": PORT, "peers": counts})
        if path in ("/events/host", "/events/drop"):
            return self.stream(path.rsplit("/", 1)[1])
        return super().do_GET()

    def do_POST(self):
        url = urlparse(self.path)
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode() if length else ""
        if url.path == "/drop":
            send("host", "drop", parse_qs(url.query).get("n", ["0"])[0])
        elif url.path == "/state":
            send("drop", "state", body.replace("\n", " "))
        else:
            return self.send_error(404)
        self.reply({"ok": True})

    def stream(self, channel):
        q = queue.Queue(maxsize=300)
        with lock:
            listeners[channel].append(q)
            mine, theirs = len(listeners[channel]), len(listeners[OTHER[channel]])
        send(OTHER[channel], "peers", str(mine))
        q.put(("peers", str(theirs)))
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        try:
            while True:
                try:
                    event, data = q.get(timeout=10)
                    self.wfile.write(("event: %s\ndata: %s\n\n" % (event, data)).encode())
                except queue.Empty:
                    self.wfile.write(b": ping\n\n")
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
            pass
        finally:
            with lock:
                listeners[channel].remove(q)
                mine = len(listeners[channel])
            send(OTHER[channel], "peers", str(mine))


if __name__ == "__main__":
    ThreadingHTTPServer.daemon_threads = True
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("Tunnel Flip is running. Leave this window open.\n")
    print("  Runner (this laptop):   http://localhost:%d/" % PORT)
    print("  Dropper (other device): http://%s:%d/?role=drop\n" % (IP, PORT))
    print("Both devices must be on the same Wi-Fi or hotspot. Ctrl+C stops the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
