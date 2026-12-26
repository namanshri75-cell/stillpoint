#!/usr/bin/env python3
"""Serve Stillpoint on localhost; all timer data stays in your browser."""

from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class QuietHandler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def log_message(self, fmt: str, *args: object) -> None:
        pass


def build_server(host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    handler = partial(QuietHandler, directory=str(Path(__file__).parent))
    return ThreadingHTTPServer((host, port), handler)


def main() -> None:
    parser = ArgumentParser(description="A quiet, local focus timer.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with build_server(args.host, args.port) as server:
        print(f"Stillpoint is ready at http://{args.host}:{args.port}")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nTimer stopped.")


if __name__ == "__main__":
    main()
