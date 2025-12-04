# NLP Game Generator - Project Writeup

## Project Overview
This project generates **game-related text content** such as storylines, quests, and NPC descriptions using a pre-trained Transformer language model.  
The goal is to produce multiple text assets that can be used in game development while experimenting with different input parameters.

---

## Model Used
- **distilgpt2** from HuggingFace Transformers
- CPU-friendly, small model for fast local execution
- Suitable for generating coherent and contextually relevant text
- Parameters like `seed` and `max_length` can be adjusted to control output

---

## Input Parameters Tested
1. **Prompt** – The user-defined text idea or story concept.
2. **Seed** – Ensures reproducibility; different seeds produce different outputs.
3. **Max_length** – Controls the length of the generated text; longer values generate more detailed stories.

---

## Experiments & Observations
| Output File        | Parameter Changed | Observation |
|-------------------|-----------------|------------|
| `story_default.txt`     | Default          | Standard story, medium length |
| `story_seed_42.txt`     | Seed=42          | Different character style and plot variation |
| `story_longer.txt`      | Max_length=250   | Longer, more detailed story with additional description |
| `game_story.txt`        | Prompt variation | Storyline changes based on prompt wording |
| `npc.txt`               | Prompt variation | Character/NPC description differs with prompt |

**Key Observations:**
- Increasing `max_length` adds more detail but can occasionally repeat phrases.  
- Changing the `seed` produces completely different story variations.  
- Rewording the prompt significantly affects plot and story style.  

---

## Outputs
- All generated outputs are saved in the `outputs/` folder.
- Includes multiple types of text assets for demonstration:
  - Game storylines
  - NPC or character descriptions
  - Longer, more descriptive quests

---

## Future Improvements
- Add **character/item generators** for automated game content.  
- Implement **Text-to-Speech** for interactive gameplay experiences.  
- Build a **web interface** for easier prompt input and output visualization.  
- Add **parameter experiments visualization** to compare multiple outputs side by side.

---

## Conclusion
This project demonstrates the application of **NLP and pre-trained Transformers** in game content generation.  
It allows controlled experimentation with parameters and produces multiple outputs, showcasing both technical skills and creativity in AI-driven game development.
