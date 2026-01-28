import unittest
from src.ip_filter import is_valid_ip

class TestIPFilter(unittest.TestCase):

    def test_valid_ipv4(self):
        self.assertTrue(is_valid_ip("192.168.1.1"))
        self.assertTrue(is_valid_ip("255.255.255.255"))

    def test_invalid_ipv4(self):
        self.assertFalse(is_valid_ip("999.888.777.666"))
        self.assertFalse(is_valid_ip("abc.def.ghi.jkl"))

    def test_valid_ipv6(self):
        self.assertTrue(is_valid_ip("2001:0db8:85a3:0000:0000:8a2e:0370:7334"))
        self.assertTrue(is_valid_ip("::1"))

    def test_invalid_ipv6(self):
        self.assertFalse(is_valid_ip("1234:5678:90ab:cdef:ghij:klmn:opqr:stuv"))

if __name__ == "__main__":
    unittest.main()
