import threading
import unittest
from urllib.request import urlopen

from app import build_server


class ServerTests(unittest.TestCase):
    def test_serves_the_app_on_an_ephemeral_local_port(self):
        server = build_server(port=0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=2) as response:
                page = response.read().decode()
            self.assertEqual(response.status, 200)
            self.assertIn("Stillpoint", page)
            self.assertIn('id="timer"', page)
            with urlopen(f"http://127.0.0.1:{server.server_port}/favicon.ico", timeout=2) as icon:
                self.assertEqual(icon.status, 204)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
