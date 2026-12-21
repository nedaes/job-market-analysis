# Job Market Data Analysis

A Python exploratory analysis of job postings, salary quality, publication-time patterns and remote-work offers.

## What it demonstrates

- Cleans salary strings and imputes missing salaries using the mean within experience levels.
- Parses posting timestamps and groups them into four periods of the day.
- Identifies data and AI roles using English and Persian keyword patterns.
- Compares the proportion of postings marked remote before versus on/after a configurable date.
- Aggregates salary measures by seniority.

## Quick start (Python 3.10+)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
python -m unittest -v
```

The bundled example is synthetic; demo salary units are arbitrary. Charts must not be read as real market statistics.

![Synthetic remote work and publication patterns](outputs/job_market_patterns.png)

![Synthetic salary comparisons](outputs/salary_levels.png)

## Use an authorized dataset

Expected CSV fields: `Salary`, `Level`, `Collaboration Type`, `Publish Time`, `Title`, `Offers Remote`.

```bash
python analysis.py --input data/job_posts.csv --cutoff 2020-02-19 --output outputs-private
```

The before/after comparison divides remote postings by the number of postings in each period, rather than using the total number as both periods' denominator. Imputation is explicitly tracked; reported salary summary statistics include imputed values, so they are not direct observations of all salaries. Salary parsing preserves the source's unit rather than converting currency. Keyword matching is heuristic.

## Provenance

Adapted from Neda Esfandiari's Quera College Data Analysis with Python coursework (June 2025); refactoring, tests and documentation were added for portfolio use. Original course datasets and assignment text are not redistributed. This is descriptive educational analysis, not causal evidence of a pandemic effect.
