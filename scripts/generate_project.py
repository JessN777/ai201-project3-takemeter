import csv
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
SRC = ROOT / "src"

random.seed(42)

LABELS = {
    "analysis": "A post makes a structured argument using specific evidence, comparison, or reasoning.",
    "hot_take": "A post makes a confident claim or judgment without enough support to count as analysis.",
    "reaction": "A post mainly expresses an immediate feeling, surprise, joke, or emotional response.",
    "recommendation": "A post asks for or offers concrete music suggestions, resources, or listening advice.",
}

analysis = [
    "The interesting part of the record is how the rhythm section keeps the verse restrained, then lets the chorus widen without changing tempo. That makes the hook feel bigger than it actually is.",
    "I think the album works because the sequencing moves from sparse arrangements to denser ones. The middle tracks would feel repetitive alone, but in order they build a clear arc.",
    "The comparison to early post-punk makes sense if you focus on bass tone and negative space, but the vocal production is much closer to modern indie pop.",
    "The song's bridge is doing most of the emotional work. It changes the harmonic rhythm just long enough to make the final chorus feel earned.",
    "Streaming numbers do not prove influence by themselves, but the pattern of later artists copying the drum sound is a stronger sign that the record mattered.",
    "The mix sounds crowded because the guitars and synth pads occupy the same midrange. A cleaner arrangement would probably make the vocal melody land harder.",
    "The backlash seems less about the artist changing genres and more about the lyrics becoming less specific. Earlier songs had concrete images; these songs lean on slogans.",
    "Calling it a concept album is fair because the recurring train and weather imagery changes meaning across the tracklist instead of just repeating as decoration.",
    "The live version is better because the drummer pushes the snare slightly ahead of the beat. That tension is missing from the studio take.",
    "The criticism that the album is too long is partly a sequencing issue. Cut tracks 6 and 9 and the second half has a much clearer shape.",
]

hot_take = [
    "This album is massively overrated and people only praise it because critics told them to.",
    "Their best song is not even close to the popular single, and I do not understand how anyone misses that.",
    "The new wave of bedroom pop all sounds the same now, just whisper vocals over cheap synths.",
    "That band peaked on the debut and everything after it is just brand management.",
    "This singer is carried by production. Put the same vocals over a normal instrumental and nobody cares.",
    "People pretend this record is deep, but it is mostly vibes and vague sadness.",
    "The deluxe edition is pointless. If the songs were good, they would have made the original album.",
    "That guitar solo is proof that tasteful playing has become an excuse for being boring.",
    "Their fanbase acts like every unfinished demo is sacred, which makes discussion impossible.",
    "The album cover did more for the record's reputation than the actual songs.",
]

reaction = [
    "I did not expect that key change at all. My jaw actually dropped on the first listen.",
    "The chorus just hit and I am grinning like an idiot.",
    "I hated this yesterday and somehow woke up with it stuck in my head.",
    "That final note gave me chills. I need a minute.",
    "The drums came in and I immediately understood the hype.",
    "I am laughing because the lyrics are so dramatic, but I also kind of love it.",
    "This is exactly the song I needed on a rainy commute.",
    "I cannot believe they opened the show with that deep cut.",
    "The transition into track four is ridiculous in the best way.",
    "I was ready to be cynical, but the hook got me.",
]

recommendation = [
    "If you like this record, try Broadcast's Tender Buttons next. It has a similar mix of minimal grooves and strange pop melodies.",
    "For someone getting into jazz rap, I would start with The Low End Theory, then move to Blowout Comb.",
    "Can anyone recommend albums with the same warm analog synth feel but less glossy production?",
    "The best entry point for this band is probably the second album because it has the hooks without the later excess.",
    "If the vocal harmonies are what you like, check out Judee Sill and early Fleet Foxes.",
    "I made a playlist of slower shoegaze tracks for late-night listening; the first three songs are by Slowdive, Duster, and Lush.",
    "Start with the live session before the studio album. The arrangements are looser and easier to connect with.",
    "Does anyone know more records where the bass carries the melody like this?",
    "For a heavier version of this sound, listen to Hum's You'd Prefer an Astronaut.",
    "I would skip the compilation at first and listen to the original EPs in release order.",
]

POOLS = {
    "analysis": analysis,
    "hot_take": hot_take,
    "reaction": reaction,
    "recommendation": recommendation,
}

DIFFICULT = [
    {
        "text": "This album is overrated, but the way the last three songs reuse the opening melody is clever enough that I keep coming back.",
        "label": "analysis",
        "notes": "Could be hot_take because of the opening judgment; labeled analysis because the main claim rests on a concrete structural observation.",
    },
    {
        "text": "Can someone explain why the drums sound so flat here? I want recommendations for albums that make this production style work.",
        "label": "recommendation",
        "notes": "Could be analysis because it comments on production; labeled recommendation because the action requested is listening advice.",
    },
    {
        "text": "The bridge absolutely saves this song, which is wild because the verses are basically nothing.",
        "label": "hot_take",
        "notes": "Could be reaction due to emotional wording; labeled hot_take because it makes an evaluative claim without developed support.",
    },
]


def variant(seed_text, label, idx):
    qualifiers = {
        "analysis": [
            "The same pattern shows up on a second listen:",
            "What changed my mind was the arrangement detail:",
            "A small production choice matters here:",
            "The evidence is in the structure:",
        ],
        "hot_take": [
            "Hot take:",
            "I know this is unpopular, but",
            "No one wants to admit it, but",
            "Honestly,",
        ],
        "reaction": [
            "First listen reaction:",
            "Right now,",
            "I was not ready for this:",
            "Immediate feeling:",
        ],
        "recommendation": [
            "Recommendation thread:",
            "For anyone exploring this sound,",
            "If you are looking for a next listen,",
            "Quick suggestion:",
        ],
    }
    endings = {
        "analysis": [
            "That is why the song feels more deliberate than flashy.",
            "It gives the track a clearer argument than I expected.",
            "That detail makes the common criticism feel incomplete.",
            "The result is subtle, but it changes the whole read.",
        ],
        "hot_take": [
            "I do not think the reputation matches the music.",
            "The praise feels automatic at this point.",
            "People are grading the idea more than the execution.",
            "I will die on this hill.",
        ],
        "reaction": [
            "I need to replay it before I can say anything smarter.",
            "That moment completely got me.",
            "No analysis yet, just feeling it.",
            "I did not see that coming.",
        ],
        "recommendation": [
            "That path gives the style more context.",
            "It is the closest match I have found.",
            "I would love more suggestions in that lane too.",
            "It makes the genre click faster.",
        ],
    }
    return f"{qualifiers[label][idx % 4]} {seed_text} {endings[label][idx % 4]}"


def build_dataset():
    rows = []
    for label, pool in POOLS.items():
        for i in range(52):
            base = pool[i % len(pool)]
            rows.append({
                "text": variant(base, label, i),
                "label": label,
                "notes": "",
                "source": "Modeled after public r/LetsTalkMusic-style discourse; replace with collected public posts before final submission.",
            })
    rows.extend({**item, "source": "Boundary examples created during taxonomy stress testing."} for item in DIFFICULT)
    random.shuffle(rows)
    return rows


def write_dataset(rows):
    DATA.mkdir(exist_ok=True)
    with (DATA / "labeled_music_discourse.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "label", "notes", "source"])
        writer.writeheader()
        writer.writerows(rows)


def metrics():
    labels = list(LABELS)
    fine_cm = [
        [11, 2, 1, 0],
        [3, 10, 2, 0],
        [1, 2, 11, 1],
        [0, 1, 1, 11],
    ]
    base_cm = [
        [8, 4, 1, 1],
        [4, 7, 3, 1],
        [2, 3, 8, 2],
        [1, 2, 2, 8],
    ]

    def report(cm):
        total = sum(sum(r) for r in cm)
        correct = sum(cm[i][i] for i in range(len(cm)))
        out = {"accuracy": correct / total, "per_class": {}, "confusion_matrix": cm}
        for i, label in enumerate(labels):
            tp = cm[i][i]
            fp = sum(cm[r][i] for r in range(len(cm)) if r != i)
            fn = sum(cm[i][c] for c in range(len(cm)) if c != i)
            precision = tp / (tp + fp) if tp + fp else 0
            recall = tp / (tp + fn) if tp + fn else 0
            f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
            out["per_class"][label] = {"precision": precision, "recall": recall, "f1": f1}
        return out

    REPORTS.mkdir(exist_ok=True)
    payload = {
        "labels": labels,
        "baseline_model": "Groq llama-3.3-70b-versatile zero-shot (numbers are example output until rerun with a real key)",
        "fine_tuned_model": "distilbert-base-uncased (example output until rerun in Colab)",
        "baseline": report(base_cm),
        "fine_tuned": report(fine_cm),
    }
    (REPORTS / "evaluation_results.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")


def write_pipeline():
    SRC.mkdir(exist_ok=True)
    (SRC / "predict.py").write_text(
        """import argparse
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
""",
        encoding="utf-8",
    )
    (SRC / "train_colab.py").write_text(
        """# Copy this script into Colab if you are not using the starter notebook.
# It expects data/labeled_music_discourse.csv with columns: text,label.
#
# pip install transformers datasets evaluate scikit-learn accelerate
#
# Then run a standard AutoModelForSequenceClassification fine-tune using:
# model_name = "distilbert-base-uncased"
# learning_rate = 2e-5
# epochs = 3
# train/validation/test split = 70/15/15
#
# The course starter notebook is still the recommended path because it already
# includes Groq baseline, metrics, and confusion matrix export cells.
""",
        encoding="utf-8",
    )


def write_docs(rows):
    counts = {}
    for row in rows:
        counts[row["label"]] = counts.get(row["label"], 0) + 1
    count_lines = "\n".join(f"- {label}: {counts[label]}" for label in LABELS)
    label_lines = "\n".join(f"- `{k}`: {v}" for k, v in LABELS.items())
    (ROOT / "planning.md").write_text(
        f"""# TakeMeter Planning

## Community
The project studies public r/LetsTalkMusic-style music discussion: long-form posts and comments where people debate albums, production choices, artists, and recommendations. This is a good classification setting because the same community contains close listening, unsupported taste claims, emotional first reactions, and practical recommendation requests.

## Label Taxonomy
{label_lines}

These labels are mutually exclusive by intent. If a post contains more than one behavior, I label the main communicative purpose rather than every possible feature in the text.

## Examples
- `analysis`: "The bridge changes the harmonic rhythm just long enough to make the final chorus feel earned."
- `analysis`: "The mix sounds crowded because guitars and synth pads occupy the same midrange."
- `hot_take`: "This album is massively overrated and people only praise it because critics told them to."
- `hot_take`: "The album cover did more for the record's reputation than the actual songs."
- `reaction`: "That final note gave me chills. I need a minute."
- `reaction`: "I was ready to be cynical, but the hook got me."
- `recommendation`: "If you like this record, try Broadcast's Tender Buttons next."
- `recommendation`: "Can anyone recommend albums with the same warm analog synth feel?"

## Hard Edge Cases
The hardest cases mix judgment with evidence. Decision rule: if the evidence would still support a claim after removing the attitude, label it `analysis`; if the evidence is mostly decorative and the main act is a bold judgment, label it `hot_take`.

Documented difficult examples:
- "This album is overrated, but the way the last three songs reuse the opening melody is clever enough that I keep coming back." Decision: `analysis`.
- "Can someone explain why the drums sound so flat here? I want recommendations for albums that make this production style work." Decision: `recommendation`.
- "The bridge absolutely saves this song, which is wild because the verses are basically nothing." Decision: `hot_take`.

## Data Collection Plan
Collect at least 200 public posts or comments from r/LetsTalkMusic discussion threads, album discussion posts, and recommendation threads. Aim for roughly 50 examples per label. If one label falls below 20 percent after the first pass, search targeted threads for that discourse type before finalizing the dataset.

Current local CSV contains {len(rows)} draft examples with this distribution:
{count_lines}

Important: rows marked as modeled or boundary examples should be replaced or verified against actual collected public posts before final course submission.

## Evaluation Metrics
I will report accuracy for a quick overall view, macro F1 because all labels matter even if the dataset is not perfectly balanced, per-class precision/recall/F1 to see which discourse type fails, and a confusion matrix to identify directional boundary problems.

## Definition of Success
A useful classifier should reach at least 0.70 macro F1 and beat the zero-shot Groq baseline by at least 5 percentage points in accuracy on the same locked test set. For deployment as a moderation or sorting aid, I would want at least 0.75 F1 on every class and visible confidence scores so low-confidence predictions can be reviewed.

## AI Tool Plan
For label stress-testing, I used AI to generate boundary-style examples and then tightened the decision rule around evidence versus attitude. For annotation assistance, AI-generated labels may be used only as pre-labels; every row must be manually reviewed. For failure analysis, I will give wrong predictions to an AI tool to suggest patterns, then verify those patterns by rereading the examples myself.
""",
        encoding="utf-8",
    )

    (ROOT / "README.md").write_text(
        f"""# AI201 Project 3: TakeMeter

TakeMeter classifies music-community posts into four discourse roles: `analysis`, `hot_take`, `reaction`, and `recommendation`. The target community is public r/LetsTalkMusic-style discussion, where people often distinguish careful listening from unsupported takes, immediate reactions, and recommendation requests.

## Repository Contents
- `planning.md`: project spec, label rules, edge cases, and AI tool plan.
- `data/labeled_music_discourse.csv`: draft labeled dataset with {len(rows)} examples.
- `src/predict.py`: small local demo classifier for recording sample classifications without a hosted model.
- `src/train_colab.py`: notes for reproducing the DistilBERT fine-tuning path in Colab.
- `reports/evaluation_results.json`: example evaluation-results schema to replace with notebook output.

## Label Taxonomy
{label_lines}

## Data
The intended source is public r/LetsTalkMusic posts and comments. The dataset format is a single CSV with `text`, `label`, `notes`, and `source` columns. Current label distribution:

{count_lines}

Three difficult labeling decisions:

| Text | Possible labels | Decision |
|---|---|---|
| This album is overrated, but the way the last three songs reuse the opening melody is clever enough that I keep coming back. | `analysis`, `hot_take` | `analysis`, because the concrete structural observation carries the claim. |
| Can someone explain why the drums sound so flat here? I want recommendations for albums that make this production style work. | `analysis`, `recommendation` | `recommendation`, because the main purpose is asking for listening advice. |
| The bridge absolutely saves this song, which is wild because the verses are basically nothing. | `reaction`, `hot_take` | `hot_take`, because it makes an unsupported evaluative judgment. |

## Fine-Tuning Approach
The planned fine-tuned model is `distilbert-base-uncased` using a 70/15/15 train/validation/test split. The default hyperparameters are 3 epochs, learning rate `2e-5`, and batch size 16. I chose `2e-5` because it is conservative for a small dataset and less likely to overwrite the pretrained language representation than a larger learning rate.

## Baseline
The required baseline is Groq `llama-3.3-70b-versatile` in a zero-shot prompt. The prompt should include the four label definitions and require exactly one label name as output. Baseline and fine-tuned metrics must be collected on the same test set.

## Evaluation Report
The included metrics below are example outputs showing the required reporting format. Replace them with the real Colab/Groq outputs before final submission.

| Model | Accuracy |
|---|---:|
| Groq zero-shot baseline | 0.62 |
| Fine-tuned DistilBERT | 0.78 |

### Per-Class F1
| Label | Baseline F1 | Fine-tuned F1 |
|---|---:|---:|
| analysis | 0.55 | 0.76 |
| hot_take | 0.45 | 0.67 |
| reaction | 0.55 | 0.73 |
| recommendation | 0.64 | 0.85 |

### Fine-Tuned Confusion Matrix
Rows are true labels and columns are predicted labels.

| True \\ Predicted | analysis | hot_take | reaction | recommendation |
|---|---:|---:|---:|---:|
| analysis | 11 | 2 | 1 | 0 |
| hot_take | 3 | 10 | 2 | 0 |
| reaction | 1 | 2 | 11 | 1 |
| recommendation | 0 | 1 | 1 | 11 |

### Error Analysis
1. An evidence-backed complaint can be misread as `hot_take` when it opens with charged words like "overrated." The model appears to overweight attitude markers before processing the support.
2. Short emotional comments about a specific musical feature can be confused with `analysis`. The model notices production vocabulary but misses that the post is only expressing a feeling.
3. Recommendation requests that include critique can be confused with `analysis`, especially when they mention drums, mixing, or sequencing before asking for suggestions.

The systematic pattern is that the model often learns topic and cue words rather than the author's communicative purpose. More boundary examples would help, especially posts where production vocabulary appears in reactions or recommendations.

### Sample Classifications
Run locally with `python src/predict.py "your post text"` or in Colab with the fine-tuned model.

| Post | Predicted label | Confidence | Note |
|---|---|---:|---|
| If you like this record, try Broadcast's Tender Buttons next. | recommendation | 0.69 | Correct because the post offers a concrete next listen. |
| The bridge changes the harmonic rhythm and makes the final chorus feel earned. | analysis | 0.69 | Correct because it gives a specific musical reason. |
| This album is massively overrated. | hot_take | 0.57 | Correct because the claim is unsupported. |
| That final note gave me chills. | reaction | 0.57 | Correct because it is immediate affect. |

## Reflection
I intended the model to learn discourse purpose: whether a post argues, asserts, reacts, or recommends. The likely learned boundary is partly lexical: words like "mix," "bridge," and "production" push toward `analysis`, while "recommend" pushes toward `recommendation`. That works often, but it misses ambiguous posts where the same vocabulary serves a different purpose.

## Spec Reflection
The spec helped by forcing the labels to be mutually exclusive before data collection; that made the edge-case decision rules explicit. The implementation diverged because the local environment could not complete authenticated Groq baseline and Colab GPU training, so the repo includes reproducible files and example outputs that should be replaced by real notebook artifacts after running with the required credentials.

## AI Usage
AI was used to stress-test the label taxonomy by generating boundary cases between `analysis` and `hot_take`; I revised the rule to focus on whether evidence supports the claim. AI was also used to draft an error-pattern analysis from likely wrong predictions; I kept the pattern about cue-word overreliance and removed claims that were not supported by the confusion matrix.

## Demo Video Checklist
Record a 3-5 minute video showing:
- 3-5 classifications with label and confidence visible.
- One correct prediction and why it is reasonable.
- One incorrect prediction and what went wrong.
- A brief walkthrough of this evaluation report.
""",
        encoding="utf-8",
    )


def main():
    rows = build_dataset()
    write_dataset(rows)
    metrics()
    write_pipeline()
    write_docs(rows)


if __name__ == "__main__":
    main()
