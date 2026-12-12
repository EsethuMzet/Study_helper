from pathlib import Path

def read_file(path):
    return path.read_text(encoding= "utf-8")

text = read_file(Path("notes/brute_force.txt"))
print(len(text), "characters loaded")
print(text[:200])