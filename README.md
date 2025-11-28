# NLTK + Flask Chatbot Demo

A minimal **intent-based chatbot** built with:

- Flask (web API + UI)
- NLTK (tokenization, POS tagging, lemmatization)
- Bag-of-Words features + Naive Bayes for **intent classification**
- External `data/intents.json` for training data and responses

This is designed as a small, readable example of how to wire NLTK into a Flask
app for simple conversational behavior.

---

## Project structure

```text
.
├─ app.py               # Flask entrypoint and routes
├─ requirements.txt     # Python dependencies
├─ chatbot/
│  └─ model.py          # NLTK preprocessing + Naive Bayes intent model
├─ data/
│  └─ intents.json      # Training data: patterns + responses
├─ templates/
│  └─ index.html        # Chat UI
└─ static/
   └─ js/
      └─ chat.js        # Frontend chat logic (calls /chat)
```

---

## Setup

### 1. Create and activate a virtual environment (optional but recommended)

```bash
python -m venv .venv
.venv\Scripts\activate  # on Windows (PowerShell)
# source .venv/bin/activate  # on macOS / Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download required NLTK data

Run Python once to download the tokenizer, tagger, and WordNet data:

```python
import nltk

nltk.download("punkt")
nltk.download("averaged_perceptron_tagger")
nltk.download("wordnet")
```

You only need to do this the first time.

---

## Running the app

From the project root:

```bash
python app.py
```

Then open your browser at:

```text
http://127.0.0.1:5000/
```

You should see the chat interface. Try messages like:

- `Hi`
- `What can you do?`
- `Thanks`
- `Bye`

---

## How it works

- `data/intents.json` defines a list of intents:
  - `tag`: name of the intent (e.g. `"greeting"`)
  - `patterns`: example user utterances
  - `responses`: possible bot replies
- On startup, `Chatbot` in `chatbot/model.py`:
  - Loads the intents
  - Normalizes all pattern texts using NLTK tokenization + lemmatization
  - Builds a vocabulary of all words
  - Creates Bag-of-Words features and trains an NLTK `NaiveBayesClassifier`
- At runtime:
  - `/chat` receives a user `message` (JSON)
  - The text is normalized and converted to Bag-of-Words features
  - The classifier predicts the most likely intent + confidence
  - A response is sampled from that intent’s `responses`
  - If confidence is low, the bot falls back to the `"fallback"` intent or a
    generic “I don’t understand” message.

---

## Editing or extending intents

Open `data/intents.json` and add new objects to the list:

```json
{
  "tag": "weather",
  "patterns": ["What's the weather?", "Is it raining?", "Weather today"],
  "responses": [
    "I can't access live weather, but you can check your favorite weather site.",
    "Not sure about the weather, but I hope it's sunny where you are!"
  ]
}
```

Then restart the Flask app:

```bash
python app.py
```

The model will retrain automatically on startup and begin using your new intent.

---

## Notes

- This is a **toy** chatbot – good for learning tokenization, lemmatization, and
  a simple intent classifier, but not for production.
- For more realistic bots, you’d typically add:
  - Better preprocessing and handling of OOV (out-of-vocabulary) words
  - More training examples per intent
  - Dialog state, slots, entities, and context
  - Persistence or external APIs


What this project is

It’s a small chatbot project made using:

Flask → to create a small website + API

NLTK → to understand text and decide what the user means

💬 How it works (super simple)
1. You open the website

When you run app.py, Flask shows a simple chat page in the browser.

2. You type something

Every message you type gets sent to a /chat API link in the Flask backend.

3. The chatbot checks your message

Inside chatbot/model.py:

It loads some example sentences and ready-made replies from intents.json.

It uses NLTK to:

Break your sentence into words (tokenize)

Convert words to their base form (lemmatize)

Turn the sentence into a “bag of words” (a simple word list)

4. It guesses what you mean

A small Naive Bayes classifier (a basic ML model) is trained when the app starts.
Using the model, it predicts which intent your message matches, like:

greeting

goodbye

help

weather
etc.

5. It sends a reply

From that intent, it picks a random response defined in intents.json.

If it’s not sure what you mean, it replies with:

“I didn’t catch that.”

🎯 In short

It’s a basic learning project that shows:

✔ how to build a tiny chatbot
✔ how to use NLTK to understand text
✔ how to connect it to a Flask web app
✔ how to control the bot’s behavior with an intents.json file