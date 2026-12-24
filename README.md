# AI organiser
Paste messy notes, get a summary and action items, and see them all on one board.

## Run it
1. Install Python 3.10 or newer. There is nothing to pip install.
2. Get a free key at https://console.groq.com/keys
3. Copy `.env.example` to `.env` and add the key.
4. Run `python app.py` and open http://localhost:8000

Without a key it runs in a much weaker keyword mode. `python try_samples.py` runs the three notes in `samples/`.
Notes are sent to Groq, so don't paste confidential ones.

## Decisions
- **The board answers "what needs me next?"** Items are grouped by urgency, then sorted by priority.
- **Missing owner or date gets its own group.** The AI is told not to guess, and you fill the gap on the board.
- **Every action shows its source quote.** Code checks that the quote is really in the notes and flags it if not.
- **Model output is validated.** Bad dates and priorities are replaced with safe values.
- **Standard library and SQLite**, so it is easy to run and read.

## How I used AI
I used Claude to design and write the code, samples and this README. In the product, a model on Groq does the extraction.

## Where the AI got it wrong
Claude's first keyword fallback kept both the old and the new plan in `samples/3_changed_plans.txt` (deploy Tuesday, then "scrap that", Thursday). Running the samples showed it. The fix drops the previous action when a sentence says "scrap that". It is a narrow patch: other wordings will still fail.

## Switching from Gemini
The first version used Gemini. It returned 401 `ACCESS_TOKEN_TYPE_UNSUPPORTED` for my key, so Claude switched the app to Groq.

## What doesn't work yet
- The Groq path has not been tested with a live key. The sample runs so far used keyword mode.
- Keyword mode misses "Lerato said she'll send the slides" and cuts no filler from voice notes.
- Only identical tasks are treated as duplicates.
- There is no editing of task text and no deleting.
- It is for one person on one computer, with no login.

## With more time
Edit and delete, smarter duplicate and change detection across notes, automated tests, and calendar export.
