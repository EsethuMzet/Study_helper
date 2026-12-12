from pathlib import Path
from google import genai

def read_file(path):
    return path.read_text(encoding= "utf-8")

text = read_file(Path("notes/brute_force.txt"))

client = genai.Client()
MODEL ="gemini-3.5-flash-lite"

response = client.models.generate_content(
    model = MODEL,
    contents= "Write 3 flashcards from these notes:\n\n"+ text, 
)

print(response.text)