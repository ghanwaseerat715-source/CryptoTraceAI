from backend.services.forensics import hashes, identify
from backend.services.cryptanalysis import caesar, atbash, vigenere, index_of_coincidence
def test_hashes():
    assert hashes(b"abc")["sha256"]=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
def test_signatures():
    assert identify(b"%PDF-1.7")=="PDF"
    assert identify(b"\\x89PNG\\r\\n\\x1a\\n")=="PNG"
def test_classical_ciphers():
    assert caesar("ABC XYZ",3)=="DEF ABC"
    assert caesar("DEF ABC",-3)=="ABC XYZ"
    assert atbash(atbash("CryptoTrace"))=="CryptoTrace"
    assert vigenere("ATTACKATDAWN","LEMON")=="LXFOPVEFRNHR"
    assert vigenere("LXFOPVEFRNHR","LEMON",True)=="ATTACKATDAWN"
def test_ic():
    assert index_of_coincidence("AAAA") == 1.0
