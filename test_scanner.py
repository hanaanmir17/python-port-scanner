import errno
import socket
import unittest
from unittest import mock

import scanner


class ScannerTests(unittest.TestCase):
    def test_listening_port_is_open(self):
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen()
            self.assertEqual(scanner.scan_port("127.0.0.1", server.getsockname()[1]), "OPEN")

    def test_refused_connection_is_closed(self):
        with mock.patch("socket.socket.connect_ex", return_value=errno.ECONNREFUSED):
            self.assertEqual(scanner.scan_port("127.0.0.1", 80), "CLOSED")

    def test_no_answer_is_filtered(self):
        with mock.patch("socket.socket.connect_ex", return_value=errno.EAGAIN):
            self.assertEqual(scanner.scan_port("127.0.0.1", 80), "FILTERED")


if __name__ == "__main__":
    unittest.main()
