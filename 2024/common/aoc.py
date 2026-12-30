import sys


class AocInput:
    def __init__(self, filename: str = "input.txt"):
        self.filename: str = sys.path[0] + "/" + filename
        self.mode: str = "r"
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
