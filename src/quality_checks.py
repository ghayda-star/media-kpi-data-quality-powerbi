"""Validation checks for audience viewing data before reporting."""
import pandas as pd
df = pd.read_csv("../tv-audience-measurement-analytics/data/synthetic_panel_viewing.csv")
checks = {
    "Duplicate sessions": df.duplicated(
        subset=["viewer_id","date","hour","channel","minutes_viewed"]).sum(),
    "Negative/zero minutes": (df.minutes_viewed <= 0).sum(),
    "Sessions over 6 hours": (df.minutes_viewed > 360).sum(),
    "Missing values": df.isna().sum().sum(),
    "Invalid hours": (~df.hour.between(0,23)).sum(),
}
for name, failed in checks.items():
    print(f"{name}: {failed} -> {'PASS' if failed == 0 else 'REVIEW'}")
