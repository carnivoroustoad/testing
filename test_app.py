from app import hello

def test_hello():
    assert hello() == "Hello, world!"

def test_hello_type():
    assert isinstance(hello(), str)
