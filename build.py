from pathlib import Path
from app import greeting
from datetime import datetime as dt

def build(out="dist"):
    d = Path(out)
    d.mkdir(exist_ok=True)
    (d/"index.html").write_text(f"<!doctype html><html><body>{dt.now()}<h1>{greeting()}</h1></body></html>")

if __name__ == "__main__":
    build()
