import argparse
from generator import GameTextGenerator
from utils import save_output

def main():
    # CLI argument parser
    parser = argparse.ArgumentParser(description="NLP Game Text Generator")

    parser.add_argument(
        "--prompt",
        type=str,
        required=True,
        help="Text prompt for generating game content"
    )

    parser.add_argument(
        "--max_length",
        type=int,
        default=150,
        help="Maximum length of the generated text"
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Seed value for deterministic output"
    )

    parser.add_argument(
        "--filename",
        type=str,
        default="generated_output.txt",
        help="Output filename"
    )

    args = parser.parse_args()

    # Initialize model with optional parameters
    model = GameTextGenerator(max_length=args.max_length, seed=args.seed)

    # Generate result
    result = model.generate(args.prompt)

    # Save output file
    path = save_output(result, args.filename)

    print(f"Generated text saved at: {path}\n")
    print("---- OUTPUT ----\n")
    print(result)


if __name__ == "__main__":
    main()
