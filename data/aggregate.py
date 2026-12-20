"""Rebuild the daily table from the cleaned İzmir EDA snapshot."""
import sys
from pathlib import Path
import pandas as pd


def aggregate(d):
    if len(d) != 23776 or d.event_date.isna().any():
        raise ValueError("Expected the July 2026 snapshot of 23,776 dated rows")
    d = d.assign(peak=d.event_hour.isin([16, 17]),
                 breakdown=d.event_type_clean.eq("Arızalı"),
                 damage=d.event_type_clean.eq("Maddi Hasarlı"))
    out = d.groupby("event_date").agg(
        incidents=("event_date", "size"),
        recorded=("intervention_recorded", "sum"),
        peak=("peak", "sum"),
        breakdown=("breakdown", "sum"),
        damage=("damage", "sum"),
        median_delay=("recorded_intervention_delay_minutes", "median"),
    )
    return out.rename_axis("date").reset_index()


if __name__ == "__main__":
    result = aggregate(pd.read_parquet(sys.argv[1]))
    result.to_csv(Path(__file__).with_name("daily.csv"), index=False, lineterminator="\n")
