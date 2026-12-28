import argparse
import json
from pathlib import Path

from analyze import summarize


def main():
    parser = argparse.ArgumentParser(
        description="HTTP Log Analyzer"
    )

    parser.add_argument("logfile", type=Path)
    args = parser.parse_args()

    try:
        with args.logfile.open(encoding="utf-8") as lines:
            result = summarize(lines)
            print(json.dumps(result, indent=4))
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()