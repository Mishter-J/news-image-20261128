from pathlib import Path
import os


SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def main() -> None:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    data = source.read_bytes()
    if not data:
        raise ValueError("entry.png is empty")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_bytes(data)


if __name__ == "__main__":
    main()
