# Media KPI Data Quality & Power BI Measures

A practical data-quality and KPI layer for audience measurement reporting:
automated validation checks on viewing data, plus the Power BI (DAX) measures
behind a channel performance dashboard.

> **Data note:** synthetic data only, with deliberately injected errors so
> every check can be seen catching something. No real data is included.

## Data quality checks (`src/quality_checks.py`)
Duplicate sessions · negative/zero minutes · implausibly long sessions ·
missing values · invalid hours · unknown channels. Output is a pass/review
report (`outputs/data_quality_report.csv`) designed to run before monthly
reporting is published — the same gatekeeping idea behind governed KPI
catalogues.

## Power BI measures (`dax/audience_measures.dax`)
Ready-to-paste DAX for: Total Minutes, Share %, Reach (viewers), Reach %,
Rating %, Average Daily Minutes, Prime-Time Share % and month-on-month
share change — with a KPI catalogue table explaining each measure, its
grain and its owner-facing definition.

## Why it matters
Ratings drive advertising money. A dashboard is only trusted when the data
feeding it is validated and every KPI has one agreed definition. This repo
shows both halves: checks that catch bad data, and measures that define
good KPIs.

## Skills demonstrated
Power BI (DAX, Power Query concepts) · data quality & governance (CDMP) ·
KPI design and cataloguing · Python validation scripting
