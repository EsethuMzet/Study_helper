import json
import csv
from pathlib import Path
from google import genai
from google.genai import types


def read_file(path):
    return path.read_text(encoding= "utf-8")

client = genai.Client()
MODEL ="gemini-3.5-flash-lite"

def generate_cards(text):
    prompt = (
        "From the notes below, write 5 flashcards that test understanding "
        "of the key ideas. Respond with a JSON list where each item has "
        '"question" and "answer" fields.\n\n' + text
    )
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)

text = read_file(Path("notes/brute_force.txt"))
cards = generate_cards(text)


for card in cards:
    print("Q:", card["question"])
    print("A:", card["answer"])
    print()

with open("flashcards.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Question", "Answer"])
    for card in cards:
        writer.writerow([card["question"], card["answer"]])

print("Saved", len(cards), "flashcards to flashcards.csv")

with open("quiz.md", "w", encoding="utf-8") as f:
    f.write("# Study Quiz\n\n")
    for i, card in enumerate(cards, 1):
        f.write(f"**Q{i}. {card['question']}**\n\n")
        f.write(f"> {card['answer']}\n\n")

print("Saved quiz to quiz.md")