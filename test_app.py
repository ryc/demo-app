from app import greeting

def test_default(): assert greeting() == "Hello, world!"
def test_named(): assert greeting("Ada") == "Hello, Ada!"

