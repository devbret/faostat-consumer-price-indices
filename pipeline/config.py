import re
from pathlib import Path

INPUT_FILE = Path("data/ConsumerPriceIndices_E_All_Data.csv")
OUTPUT_FILE = Path("cpi_long.csv")

MONTH_MAP = {
    "january": 1, "february": 2, "march": 3, "april": 4,
    "may": 5, "june": 6, "july": 7, "august": 8,
    "september": 9, "october": 10, "november": 11, "december": 12,
}

YEAR_COL_RE = re.compile(r"^Y(\d{4})([FN])?$")