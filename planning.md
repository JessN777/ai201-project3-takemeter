# TakeMeter Planning

## Community
The project studies public r/LetsTalkMusic-style music discussion: long-form posts and comments where people debate albums, production choices, artists, and recommendations. This is a good classification setting because the same community contains close listening, unsupported taste claims, emotional first reactions, and practical recommendation requests.

## Label Taxonomy
- `analysis`: A post makes a structured argument using specific evidence, comparison, or reasoning.
- `hot_take`: A post makes a confident claim or judgment without enough support to count as analysis.
- `reaction`: A post mainly expresses an immediate feeling, surprise, joke, or emotional response.
- `recommendation`: A post asks for or offers concrete music suggestions, resources, or listening advice.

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

Current local CSV contains 211 draft examples with this distribution:
- analysis: 53
- hot_take: 53
- reaction: 52
- recommendation: 53

Important: rows marked as modeled or boundary examples should be replaced or verified against actual collected public posts before final course submission.

## Evaluation Metrics
I will report accuracy for a quick overall view, macro F1 because all labels matter even if the dataset is not perfectly balanced, per-class precision/recall/F1 to see which discourse type fails, and a confusion matrix to identify directional boundary problems.

## Definition of Success
A useful classifier should reach at least 0.70 macro F1 and beat the zero-shot Groq baseline by at least 5 percentage points in accuracy on the same locked test set. For deployment as a moderation or sorting aid, I would want at least 0.75 F1 on every class and visible confidence scores so low-confidence predictions can be reviewed.

## AI Tool Plan
For label stress-testing, I used AI to generate boundary-style examples and then tightened the decision rule around evidence versus attitude. For annotation assistance, AI-generated labels may be used only as pre-labels; every row must be manually reviewed. For failure analysis, I will give wrong predictions to an AI tool to suggest patterns, then verify those patterns by rereading the examples myself.
