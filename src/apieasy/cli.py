import argparse
from .server import run

def main():
    parser = argparse.ArgumentParser(description="Run apieasy API server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)

    args = parser.parse_args()
    run(args.host, args.port)
