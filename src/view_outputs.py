import os

def main():
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")

    txt_files = [f for f in os.listdir(output_dir) if f.endswith(".txt")]

    if not txt_files:
        print("No .txt files found in outputs/ folder.")
        return

    for file in txt_files:
        print(f"\n--- {file} ---\n")
        with open(os.path.join(output_dir, file), "r", encoding="utf-8") as f:
            print(f.read())
        print("\n" + "-"*50 + "\n")

if __name__ == "__main__":
    main()
