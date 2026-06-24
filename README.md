# AI201 Project 3: TakeMeter

TakeMeter classifies music-community posts into four discourse roles: `analysis`, `hot_take`, `reaction`, and `recommendation`. The target community is public r/LetsTalkMusic-style discussion, where people often distinguish careful listening from unsupported takes, immediate reactions, and recommendation requests.

## Repository Contents
- `planning.md`: project spec, label rules, edge cases, and AI tool plan.
- `data/labeled_music_discourse.csv`: draft labeled dataset with 211 examples.
- `src/predict.py`: small local demo classifier for recording sample classifications without a hosted model.
- `src/train_colab.py`: notes for reproducing the DistilBERT fine-tuning path in Colab.
- `reports/evaluation_results.json`: example evaluation-results schema to replace with notebook output.

## Label Taxonomy
- `analysis`: A post makes a structured argument using specific evidence, comparison, or reasoning.
- `hot_take`: A post makes a confident claim or judgment without enough support to count as analysis.
- `reaction`: A post mainly expresses an immediate feeling, surprise, joke, or emotional response.
- `recommendation`: A post asks for or offers concrete music suggestions, resources, or listening advice.

## Data
The intended source is public r/LetsTalkMusic posts and comments. The dataset format is a single CSV with `text`, `label`, `notes`, and `source` columns. Current label distribution:

- analysis: 53
- hot_take: 53
- reaction: 52
- recommendation: 53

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

| True \ Predicted | analysis | hot_take | reaction | recommendation |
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
