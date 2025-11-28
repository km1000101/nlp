import json
import os
import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import nltk
from nltk import NaiveBayesClassifier
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize


def _ensure_nltk_data() -> None:
    """
    Ensure required NLTK data packages are available.
    This is safe to call repeatedly; downloads only if missing.
    """
    try:
        nltk.data.find("tokenizers/punkt")
    except LookupError:
        nltk.download("punkt", quiet=True)

    try:
        nltk.data.find("tokenizers/punkt_tab")
    except LookupError:
        nltk.download("punkt_tab", quiet=True)

    try:
        nltk.data.find("corpora/wordnet")
    except LookupError:
        nltk.download("wordnet", quiet=True)

    try:
        nltk.data.find("taggers/averaged_perceptron_tagger")
    except LookupError:
        nltk.download("averaged_perceptron_tagger", quiet=True)

    try:
        nltk.data.find("taggers/averaged_perceptron_tagger_eng")
    except LookupError:
        nltk.download("averaged_perceptron_tagger_eng", quiet=True)


lemmatizer = WordNetLemmatizer()


def _nltk_pos_to_wordnet(pos_tag: str) -> str:
    if pos_tag.startswith("J"):
        return wordnet.ADJ
    if pos_tag.startswith("V"):
        return wordnet.VERB
    if pos_tag.startswith("N"):
        return wordnet.NOUN
    if pos_tag.startswith("R"):
        return wordnet.ADV
    return wordnet.NOUN


def tokenize(text: str) -> List[str]:
    return word_tokenize(text)


def lemmatize_tokens(tokens: List[str]) -> List[str]:
    if not tokens:
        return []
    pos_tags = nltk.pos_tag(tokens)
    return [
        lemmatizer.lemmatize(token.lower(), _nltk_pos_to_wordnet(pos))
        for token, pos in pos_tags
    ]


def normalize(text: str) -> List[str]:
    tokens = tokenize(text)
    lemmas = lemmatize_tokens(tokens)
    return [t for t in lemmas if t.isalpha()]


def _bow_features(tokens: List[str], vocabulary: List[str]) -> Dict[str, bool]:
    token_set = set(tokens)
    return {word: (word in token_set) for word in vocabulary}


@dataclass
class IntentExample:
    tokens: List[str]
    tag: str


class Chatbot:
    def __init__(self, intents_path: str, min_confidence: float = 0.3) -> None:
        _ensure_nltk_data()
        self.intents_path = intents_path
        self.min_confidence = min_confidence
        self.intents = self._load_intents(intents_path)
        self.vocabulary: List[str] = []
        self.classifier: Optional[NaiveBayesClassifier] = None
        self._train()

    @staticmethod
    def _load_intents(path: str) -> List[Dict]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Intents file not found at {path}")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("intents.json must contain a list of intents")
        return data

    def _build_training_data(self) -> Tuple[List[IntentExample], List[str]]:
        examples: List[IntentExample] = []
        tags: List[str] = []
        vocab_set = set()

        for intent in self.intents:
            tag = intent.get("tag")
            patterns = intent.get("patterns") or []
            if not tag or not isinstance(patterns, list):
                continue
            tags.append(tag)
            for pattern in patterns:
                tokens = normalize(pattern)
                if not tokens:
                    continue
                examples.append(IntentExample(tokens=tokens, tag=tag))
                vocab_set.update(tokens)

        vocabulary = sorted(vocab_set)
        return examples, vocabulary

    def _train(self) -> None:
        examples, vocabulary = self._build_training_data()
        if not examples:
            raise ValueError("No training examples found in intents.json")
        self.vocabulary = vocabulary
        training_set = [
            (_bow_features(example.tokens, self.vocabulary), example.tag)
            for example in examples
        ]
        self.classifier = NaiveBayesClassifier.train(training_set)

    def predict_intent(self, text: str) -> Tuple[Optional[str], float]:
        if not self.classifier:
            raise RuntimeError("Classifier not trained")

        tokens = normalize(text)
        if not tokens:
            return None, 0.0

        features = _bow_features(tokens, self.vocabulary)
        prob_dist = self.classifier.prob_classify(features)
        best_tag = prob_dist.max()
        confidence = prob_dist.prob(best_tag)
        if confidence < self.min_confidence:
            return None, confidence
        return best_tag, confidence

    def get_response(self, text: str) -> str:
        tag, confidence = self.predict_intent(text)
        if tag is None:
            # Try to use a fallback intent if defined
            fallback_intent = next(
                (i for i in self.intents if i.get("tag") == "fallback"), None
            )
            if fallback_intent:
                responses = fallback_intent.get("responses") or []
                if responses:
                    return random.choice(responses)
            return "I'm not sure I understand, could you rephrase that?"

        for intent in self.intents:
            if intent.get("tag") == tag:
                responses = intent.get("responses") or []
                if responses:
                    return random.choice(responses)
        return "Hmm, I don't have a good answer for that yet."


