from generator import GameTextGenerator
from utils import save_output

def run_experiments():
    prompt = "Create a fantasy quest where a hero must travel into a cursed forest."

    # Experiment 1: Default settings
    model1 = GameTextGenerator()
    story1 = model1.generate(prompt)
    save_output(story1, "story_default.txt")

    # Experiment 2: Change seed
    model2 = GameTextGenerator(seed=42)
    story2 = model2.generate(prompt)
    save_output(story2, "story_seed_42.txt")

    # Experiment 3: Longer output
    model3 = GameTextGenerator(max_length=250)
    story3 = model3.generate(prompt)
    save_output(story3, "story_longer.txt")

    print("All experiment files saved in outputs/ folder.")

if __name__ == "__main__":
    run_experiments()
