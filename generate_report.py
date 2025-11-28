from datetime import date
from pathlib import Path
from textwrap import wrap

from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas


def build_sections():
    return [
        (
            "Abstract",
            (
                "This document captures the design and implementation of a minimal "
                "intent-based chatbot built with Flask, NLTK text processing, and a "
                "Naive Bayes classifier. The project automates conversational replies "
                "for a curated set of intents defined in data/intents.json and "
                "demonstrates how lightweight NLP tooling can power an interactive "
                "FAQ assistant."
            ),
        ),
        (
            "1. Introduction",
            (
                "The repository hosts a learning-focused chatbot that showcases the "
                "end-to-end path from natural language preprocessing to a web-delivered "
                "experience. Unlike the uploaded reference solution that relies on "
                "sentence transformers and Streamlit, this build keeps the stack "
                "intentionally small. Tokenization, POS tagging, and lemmatization are "
                "carried out with NLTK; Bag-of-Words features feed a Naive Bayes "
                "classifier; Flask provides both the API and the chat user interface."
            ),
        ),
        (
            "2. Problem Statement",
            (
                "Learners who wish to experiment with conversational AI often face "
                "steep setup requirements or opaque model pipelines. The goal of this "
                "project is to offer a transparent implementation where each step—data "
                "definition, preprocessing, model training, and serving—can be read in a "
                "single sitting, while still delivering immediate intent-aware responses "
                "for greetings, thanks, and fallback flows."
            ),
        ),
        (
            "3. Objectives",
            "\n".join(
                [
                    "- Build a reproducible NLP pipeline that turns short example "
                    "utterances into training data.",
                    "- Serve the classifier through an HTTP endpoint that frontend code "
                    "can call via fetch.",
                    "- Provide a polished chat UI that makes it easy to demo intents and "
                    "inspect behavior.",
                    "- Keep the system editable by storing intents in a plain JSON file "
                    "and retraining on startup.",
                ]
            ),
        ),
        (
            "4. Methodology",
            "\n".join(
                [
                    "4.1 Dataset Preparation: Intents are authored in data/intents.json "
                    "with tags, example patterns, and candidate responses. The training "
                    "data purposely stays tiny to emphasize readability.",
                    "4.2 NLP Pipeline: The Chatbot class in chatbot/model.py normalizes "
                    "every pattern using word_tokenize and WordNetLemmatizer. POS tags "
                    "are mapped to WordNet categories so that run/ran/running collapse to "
                    "a single form, and non-alphabetic tokens are discarded to keep the "
                    "vocabulary clean.",
                    "4.3 Feature Engineering & Model: normalize() outputs lemmas which "
                    "are transformed into boolean Bag-of-Words features by "
                    "_bow_features(). A NaiveBayesClassifier supplied by NLTK is trained "
                    "during app startup; confidence thresholds protect against "
                    "overconfident guesses.",
                    "4.4 Flask Service Layer: app.py wires two routes: “/” renders "
                    "templates/index.html, while “/chat” accepts JSON {\"message\"}, "
                    "validates it, and returns chatbot.get_response(message).",
                    "4.5 Frontend Interaction: templates/index.html plus "
                    "static/js/chat.js implement a modern card-style chat surface. The "
                    "script renders conversation bubbles, posts user text via "
                    "fetch('/chat'), and seeds the experience with a welcome message.",
                ]
            ),
        ),
        (
            "5. System Architecture",
            "\n".join(
                [
                    "User Interface: Single-page HTML + CSS card with responsive layout "
                    "and keyboard shortcuts.",
                    "API Layer: Flask application hosting synchronous routes and JSON "
                    "serialization.",
                    "NLP Processing Layer: Chatbot class handling normalization, feature "
                    "extraction, classification, and response sampling.",
                    "Data Layer: intents.json acts as the knowledge base, and loading "
                    "happens fresh on every process start, guaranteeing edits are picked "
                    "up immediately.",
                    "Fallback Logic: If the classifier confidence is low, the bot falls "
                    "back to the intent tagged “fallback” to keep conversations graceful.",
                ]
            ),
        ),
        (
            "6. Technologies Used",
            "\n".join(
                [
                    "- Python 3.9",
                    "- Flask for routing and templating",
                    "- NLTK (tokenizers, averaged perceptron POS tagger, WordNet "
                    "lemmatizer, Naive Bayes)",
                    "- HTML/CSS + vanilla JavaScript for the frontend",
                    "- Fetch API for asynchronous chat requests",
                ]
            ),
        ),
        (
            "7. Code Implementation Summary",
            (
                "chatbot/model.py defines utility functions for tokenization and "
                "lemmatization, converts each pattern sentence into IntentExample "
                "objects, builds a sorted vocabulary, and trains "
                "NaiveBayesClassifier.train() on Bag-of-Words features. get_response() "
                "orchestrates prediction, confidence handling, and response selection. "
                "app.py instantiates Chatbot once, exposes the index template, and the "
                "/chat endpoint that accepts POST JSON, strips whitespace, rejects empty "
                "messages, and returns reply text. static/js/chat.js formats chat rows, "
                "handles optimistic UI updates, and plays both Enter submit and "
                "Ctrl+Enter shortcuts. templates/index.html hosts all styling, the chat "
                "window scaffold, and a footer credit row highlighting Flask + NLTK + "
                "Bag-of-Words."
            ),
        ),
        (
            "8. Results and Testing",
            (
                "Sample prompts such as “Hi”, “What can you do?”, “Thanks”, and “Bye” "
                "all map to their expected intents with high probability, producing "
                "varied canned responses that demonstrate the random selection logic. "
                "Invalid input (blank messages or network failures) are surfaced in the UI "
                "through friendly errors, ensuring the demo is robust for live "
                "presentations."
            ),
        ),
        (
            "9. Advantages",
            "\n".join(
                [
                    "- Minimal dependency footprint; everything runs with "
                    "pip install -r requirements.txt and a small NLTK download.",
                    "- Intents remain human-editable, making it easy to add new "
                    "capabilities like FAQ answers or help text.",
                    "- Clear separation of preprocessing, model training, API, and UI "
                    "layers for instructional walkthroughs.",
                    "- Deterministic behavior suitable for labs, documentation, or "
                    "coursework demos.",
                ]
            ),
        ),
        (
            "10. Limitations",
            "\n".join(
                [
                    "- Coverage is limited to the intents defined in the JSON file; "
                    "scaling to dozens of intents requires more examples per tag.",
                    "- Bag-of-Words ignores word order and context, so nuanced queries "
                    "may be misclassified.",
                    "- The model currently retrains on every process start, which is "
                    "acceptable for a demo but inefficient for larger datasets.",
                    "- There is no persistence of conversation history beyond the page "
                    "session.",
                ]
            ),
        ),
        (
            "11. Conclusion",
            (
                "The project proves that approachable tooling can deliver an explainable "
                "chatbot without external APIs or heavyweight models. By grounding the "
                "logic in concise Python modules and a focused UI, the repository serves "
                "as a solid foundation for students or engineers who want to internalize "
                "each step of an intent-based assistant."
            ),
        ),
        (
            "12. Future Scope",
            "\n".join(
                [
                    "- Expand intents.json with domain-specific content such as "
                    "admissions, labs, or schedules.",
                    "- Introduce confidence-based clarifying questions instead of a "
                    "single fallback string.",
                    "- Package the Chatbot class as a reusable module and add unit tests "
                    "for normalization and prediction.",
                    "- Experiment with richer vectorizers (TF-IDF) or switch to "
                    "lightweight transformer embeddings while keeping the Flask "
                    "endpoints unchanged.",
                ]
            ),
        ),
    ]


def write_report(pdf_path: Path) -> None:
    width, height = LETTER
    margin = 50
    line_height = 14
    sections = build_sections()
    canvas_obj = canvas.Canvas(str(pdf_path), pagesize=LETTER)
    page = 1
    y = height - 70

    def draw_header(page_num: int) -> None:
        canvas_obj.setFont("Helvetica-Bold", 12)
        canvas_obj.drawString(margin, height - 50, "NLTK Chatbot Project Report")
        canvas_obj.setFont("Helvetica", 10)
        canvas_obj.drawString(margin, height - 64, f"Date: {date.today().isoformat()}")
        canvas_obj.drawRightString(
            width - margin, height - 50, f"Dept. of CSE-AI | Page {page_num}"
        )

    draw_header(page)

    for title, body in sections:
        if y < 120:
            canvas_obj.showPage()
            page += 1
            y = height - 70
            draw_header(page)

        canvas_obj.setFont("Helvetica-Bold", 12)
        canvas_obj.drawString(margin, y, title)
        y -= line_height * 1.6

        canvas_obj.setFont("Helvetica", 11)
        for paragraph in body.split("\n"):
            if not paragraph.strip():
                y -= line_height
                continue
            wrapped_lines = wrap(paragraph, 90)
            for line in wrapped_lines:
                if y < 80:
                    canvas_obj.showPage()
                    page += 1
                    y = height - 70
                    draw_header(page)
                    canvas_obj.setFont("Helvetica", 11)
                canvas_obj.drawString(margin, y, line)
                y -= line_height
            y -= line_height * 0.2
        y -= line_height * 0.4

    canvas_obj.save()


if __name__ == "__main__":
    write_report(Path("NLTK_Chatbot_Project_Report.pdf"))


