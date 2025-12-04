# NLP Game  Generator

A Python project that generates **game-related text assets** such as storylines, quests, and NPCs using a pre-trained Transformer model.  
CPU-friendly and easy to run locally.

---

## Features
- Generate text from a user-defined prompt.
- Experiment with parameters: `seed`, `max_length`.
- Multiple outputs saved automatically in `outputs/`.
- Optional script to view all generated outputs in terminal (`view_outputs.py`).
- CPU-only model, no GPU required.

---

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd nlp-game-text-generator

Install dependencies:

pip install -r requirements.txt

Usage
1️⃣ Generate a single story:
python src/generate.py


Enter your prompt when asked.

Output saved as outputs/story_generated.txt.

2️⃣ Run parameter experiments:
python src/experiment.py


Generates multiple outputs:

story_default.txt

story_seed_42.txt

story_longer.txt

3️⃣ Optional: View all outputs in terminal
python src/view_outputs.py


Prints all .txt outputs in outputs/ folder for quick review.

Sample Outputs

game_story.txt — Default story

npc.txt — Character/NPC story

generated_story.txt — Longer story

Model

Using distilgpt2 (small, fast Transformer model suitable for CPU)

HuggingFace Transformers library.

Observations

Changing seed produces different story variations.

Increasing max_length generates longer, more detailed stories.

Slight prompt wording changes significantly affect story style and plot direction.

Future Improvements

Add character/item generators.

Add interactive Text-to-Speech for game characters.

Web interface for easier story creation.

Folder Structure
nlp-game-text-generator/
│
├── src/                  # Python scripts
│   ├── generate.py
│   ├── experiment.py
│   ├── generator.py
│   ├── utils.py
│   └── view_outputs.py  # Optional
├── outputs/              # All generated outputs
├── requirements.txt
├── README.md
└── writeup.md