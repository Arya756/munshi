"""Word error rate of the vision model on samples/*.jpg against matching .txt files."""
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from PIL import Image

PROMPT = ("Transcribe the handwriting exactly as written. Do not fix any mistakes. "
          "Write [unclear] if you cannot read something. Return only the text.")


def word_errors(truth, guess):
    row = list(range(len(guess) + 1))
    for i, t in enumerate(truth, 1):
        prev, row[0] = row[0], i
        for j, g in enumerate(guess, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (t != g))
    return row[-1]


load_dotenv()
client = genai.Client()
model = os.getenv("VISION_MODEL", "gemini-4-hydrogen")
results = Path("eval/results")
results.mkdir(exist_ok=True)
errors = words = 0

for image in sorted(Path("samples").glob("*.jpg")):
    truth_file = image.with_suffix(".txt")
    if not truth_file.exists():
        continue
    saved = results / f"{image.stem}.{model}.txt"
    if not saved.exists():  # never spend quota twice on one page
        reply = client.models.generate_content(model=model, contents=[Image.open(image), PROMPT])
        saved.write_text(reply.text or "", encoding="utf-8")
    truth = truth_file.read_text(encoding="utf-8").split()
    e = word_errors(truth, saved.read_text(encoding="utf-8").split())
    errors, words = errors + e, words + len(truth)
    print(f"{image.name}: {e}/{len(truth)} words wrong")

print(f"WER: {errors / words:.1%}" if words else "No samples with .txt files found.")
