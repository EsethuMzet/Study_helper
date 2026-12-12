# Study Helper

A Python tool that turns lecture notes into flashcards and a quiz using AI.

Drop your notes (`.txt`, `.md` or `.pdf`) into a folder, run one command, and get:

- `flashcards.csv`: ready to import into Anki or Quizlet
- `quiz.md`: a readable quiz with answers you can reveal

## The problem

Studying from long notes is slow. Writing good flashcards by hand takes almost as long as reading the material. This tool automates that step: it reads your notes, asks an AI model to write questions that test understanding of the key ideas, and saves them in formats you can study from straight away.

## How it works

1. Reads every `.txt`, `.md` and `.pdf` file in the `notes/` folder
2. Sends each file's text to the Google Gemini API with instructions to return flashcards as JSON
3. Parses the JSON into a Python list of question/answer pairs
4. Writes the results to `flashcards.csv` and `quiz.md`

## Tools used

- Python 3
- Google Gemini API (`google-genai`)
- `pypdf` for reading PDF files
- Standard library: `json`, `csv`, `pathlib`

## Setup

1. Clone the repository and open the folder:

   ```
   git clone https://github.com/[YOUR-USERNAME]/study-helper.git
   cd study-helper
   ```

2. Install the dependencies:

   ```
   pip install google-genai pypdf
   ```

3. Get a free API key from [Google AI Studio](https://aistudio.google.com) and set it as an environment variable.

   Windows (PowerShell):

   ```
   $env:GEMINI_API_KEY="your-key-here"
   ```

   Mac / Linux:

   ```
   export GEMINI_API_KEY="your-key-here"
   ```

   The key is read from the environment and is never stored in the code.

## Usage

1. Put your notes in the `notes/` folder
2. Run:

   ```
   python study_helper.py
   ```

3. Find the results in `flashcards.csv` and `quiz.md`

## Example output

Input: a page of biology notes on [TOPIC].

`quiz.md`:

```
**Q1. [Example question generated from your notes]**

> [Example answer]
```

[Paste 2-3 real flashcards from your own output here, and add a screenshot of the quiz.]

## Limitations and future improvements

- Very long files are truncated to keep requests small
- Flashcard quality depends on the quality of the notes and the model
- Planned: difficulty levels, multiple-choice questions, and an interactive terminal quiz mode

## Notes on the AI model

This project uses Gemini through its free tier. Model names change over time; if you get a "model not found" error, update the `MODEL` constant at the top of `study_helper.py`.
