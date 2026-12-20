import pandas as pd

from .config import MONTH_MAP, YEAR_COL_RE


def month_to_num(m):
    if pd.isna(m):
        return pd.NA
    key = str(m).strip().lower()
    return MONTH_MAP.get(key, pd.NA)


def wide_to_long(df):
    year_related = [c for c in df.columns if YEAR_COL_RE.match(str(c).strip())]
    id_cols = [c for c in df.columns if c not in year_related]

    years = sorted({
        int(YEAR_COL_RE.match(c).group(1))
        for c in year_related
        if YEAR_COL_RE.match(c).group(2) is None
    })

    pieces = []
    for y in years:
        val_col = f"Y{y}"
        flag_col = f"Y{y}F"
        note_col = f"Y{y}N"

        if val_col not in df.columns:
            continue

        tmp = df[id_cols].copy()
        tmp["year"] = y

        tmp["value"] = pd.to_numeric(df[val_col], errors="coerce")

        tmp["flag"] = df[flag_col] if flag_col in df.columns else pd.NA
        tmp["note"] = df[note_col] if note_col in df.columns else pd.NA

        pieces.append(tmp)

    out = pd.concat(pieces, ignore_index=True)

    month_col = None
    for c in out.columns:
        if str(c).strip().lower() in ("months", "month"):
            month_col = c
            break

    if month_col:
        out[month_col] = out[month_col].astype(str).str.strip()
        out["month_num"] = out[month_col].map(month_to_num)
        out = out.dropna(subset=["month_num"])
        out["month_num"] = out["month_num"].astype(int)

    out = out.dropna(subset=["value"])

    keep = [
        c
        for c in ("Area", "Item", "Unit", "year", "month_num", "value", "flag", "note")
        if c in out.columns
    ]
    out = out[keep]

    sort_cols = [c for c in ("Area", "Item", "year", "month_num") if c in out.columns]
    out.sort_values(sort_cols, inplace=True, kind="mergesort")

    return out