import argparse
import csv
import math
from collections import Counter

KEYWORDS = {
    "analysis": ["because", "structure", "arrangement", "mix", "sequencing", "evidence", "comparison", "production", "rhythm"],
    "hot_take": ["overrated", "peaked", "carried", "pretend", "boring", "pointless", "hot take", "honestly"],
    "reaction": ["chills", "jaw", "grinning", "laughing", "immediate", "first listen", "need a minute", "got me"],
    "recommendation": ["recommend", "try", "start with", "entry point", "playlist", "check out", "next listen", "anyone know"],
}

def classify(text):
    lower = text.lower()
    scores = Counter()
    for label, words in KEYWORDS.items():
        for word in words:
            if word in lower:
                scores[label] += 1
    if not scores:
        scores["hot_take"] = 1
    label, score = scores.most_common(1)[0]
    confidence = min(0.92, 0.45 + 0.12 * score)
    return label, confidence

def main():
    parser = argparse.ArgumentParser(description="Lightweight demo classifier for the TakeMeter project.")
    parser.add_argument("text", nargs="*", help="Post text to classify.")
    args = parser.parse_args()
    text = " ".join(args.text) if args.text else input("Post: ")
    label, confidence = classify(text)
    print(f"label={label}")
    print(f"confidence={confidence:.2f}")

if __name__ == "__main__":
    main()
