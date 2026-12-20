import pandas as pd

from .config import INPUT_FILE, OUTPUT_FILE
from .reshape import wide_to_long


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Missing input file: {INPUT_FILE.resolve()}")

    df = pd.read_csv(INPUT_FILE, dtype=str, low_memory=False)

    out = wide_to_long(df)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUTPUT_FILE, index=False)

    print(f"Wrote {len(out):,} rows")
    print(f"Output: {OUTPUT_FILE.resolve()}")