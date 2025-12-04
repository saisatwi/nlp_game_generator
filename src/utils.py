import os

def save_output(text, filename="output.txt"):
    # Get absolute path of current project folder (same folder where utils.py is)
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Create /outputs folder inside project
    outputs_dir = os.path.join(base_dir, "outputs")
    os.makedirs(outputs_dir, exist_ok=True)

    # Full file path
    path = os.path.join(outputs_dir, filename)

    # Save file
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return path
