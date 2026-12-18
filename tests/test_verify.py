import unittest
from pathlib import Path
from tools.verify import check

class TestVerifier(unittest.TestCase):
    def setUp(self):
        self.text=(Path(__file__).resolve().parents[1]/'evidence/excerpts/run02.txt').read_text()
        self.args=('mlkem768x25519-sha256','ssh-mldsa44-ed25519','yes')
    def test_valid(self): check(self.text,*self.args)
    def test_wrong_algorithm(self):
        with self.assertRaises(ValueError): check(self.text.replace('kex: host key algorithm: ssh-mldsa44-ed25519','kex: host key algorithm: ssh-ed25519'),*self.args)
    def test_duplicate(self):
        with self.assertRaises(ValueError): check(self.text+self.text,*self.args)
    def test_missing_newkeys(self):
        with self.assertRaises(ValueError): check(self.text.replace('debug1: SSH2_MSG_NEWKEYS received',''),*self.args)
    def test_mismatch(self):
        with self.assertRaises(ValueError): check(self.text.replace('is known and matches','does not match'),*self.args)
    def test_early_denial(self):
        with self.assertRaises(ValueError): check('Permission denied (publickey).\n'+self.text,*self.args)
