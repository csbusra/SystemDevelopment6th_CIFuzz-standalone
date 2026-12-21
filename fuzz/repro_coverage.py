
import sys
import os

# Add the src directory to the system path
sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

from fuzz_calculator import TestOneInput as TestCalculatorInput
from fuzz_string_calculator import TestOneInput as TestStringCalculatorInput


def run_corpus(corpus_dir, test_function):
    """
    Reads files from a corpus directory and replays them
    against the specified fuzzing target function.
    """
    if not os.path.exists(corpus_dir):
        print(f"Skipping {corpus_dir}")
        return

    files = os.listdir(corpus_dir)

    for fname in files:
        path = os.path.join(corpus_dir, fname)

        # Skip directories and hidden files
        if not os.path.isfile(path) or fname.startswith("."):
            continue

        with open(path, "rb") as f:
            data = f.read()

        try:
            test_function(data)
        except SystemExit:
            continue
        except Exception:
            # Continue replaying other inputs for coverage collection
            pass


if __name__ == "__main__":
    # Replay each corpus using its corresponding fuzzing target
    if len(sys.argv) > 1:
        for corpus_dir in sys.argv[1:]:
            if "string" in corpus_dir.lower():
                run_corpus(corpus_dir, TestStringCalculatorInput)
            else:
                run_corpus(corpus_dir, TestCalculatorInput)
