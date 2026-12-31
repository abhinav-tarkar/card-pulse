# Card Pulse

[![Live](https://img.shields.io/badge/Live_dashboard-open-a8b08c?style=flat-square&logo=github&logoColor=black)](https://abhinav-tarkar.github.io/card-pulse/) ![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white) ![No dependencies](https://img.shields.io/badge/dependencies-none-success?style=flat-square) [![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

**Banks in India are issuing credit cards faster than people use them.** This project sizes the gap with RBI data and designs a first-90-days activation journey a card issuer could ship.

[**Live dashboard**](https://abhinav-tarkar.github.io/card-pulse/) · [Portfolio](https://abhinav-tarkar.github.io/) · [Dataset](https://github.com/abhinav-tarkar/india-payments-data)

![Card Pulse dashboard](docs/screenshot.webp)

## The signal

| Measure | Value |
| --- | --- |
| Credit cards outstanding, Oct 2026 | 126.7 million |
| Cards added, Jan → Oct 2026 | +10.07 million (+8.6%) |
| Monthly spend per card, Jan → Sep 2026 | ₹17,145 → ₹16,281 (−5.0%) |
| Spend per card, Oct 2026 (festive month) | ₹19,334, about 3% above Oct 2025 |
| Spend per card, Sep and Oct 2026 together vs 2025 | about −6% |

Online festive sales began on 23 September in 2025 and 8 October in 2026, so September and October are compared together.

**By issuer.** Outside the festive month, spend per card fell from January to April at SBI Card (−1.8%), ICICI Bank (−9.7%) and Axis Bank (−4.5%), and rose only 1.5% at HDFC Bank, while all four kept adding cards. HDFC Bank cards average far more spend than Axis Bank cards (about ₹21,700 vs ₹14,300 in January).

## The product

A 90-day activation journey for new cardholders:

1. **First-spend nudge** within 7 days of delivery, tied to cashback on the first three spends.
2. **Pick-your-category welcome offer** so the card fits a habit the customer already has.
3. **Small-ticket rail**: one-tap UPI linking where the issuer offers a RuPay variant.
4. **Plain-language first bill** with two reminders before the due date.

**North star:** spend per card in the first 90 days. **Guardrails:** 90-day delinquency, complaints per 10,000 new cards, reward cost per activated card.

## Discovery plan

The data shows the gap, not the reason. Next step: 10 interviews with people who got a card in the last year and rarely use it. The hypotheses and interview guide are on the [dashboard](https://abhinav-tarkar.github.io/card-pulse/#discovery). *Status: not yet run.*

## Measuring the fix

The top-ranked feature, the first-spend nudge, is measured in [Activation Lab](https://abhinav-tarkar.github.io/projects/activation-lab/): a funnel, monthly cohorts and an A/B test with a guardrail, on clearly labelled synthetic data.

## How to use

**1. View it online (no setup).** Open the [live dashboard](https://abhinav-tarkar.github.io/card-pulse/). It works on phones and desktops.

**2. Run it on your computer.** You need [Python 3](https://www.python.org/downloads/). Nothing else to install: the script uses only the standard library.

```bash
git clone https://github.com/abhinav-tarkar/card-pulse.git
cd card-pulse
python3 analysis.py        # on Windows: python analysis.py
```

It prints a month-by-month table of cards outstanding, spend and spend per card (with an index where January = 100), the growth in cards since January, spend per card for HDFC Bank, SBI Card and ICICI Bank in April, and the January, April and October trend for HDFC Bank, SBI Card, ICICI Bank and Axis Bank.

To view the dashboard offline, open `index.html` in any browser (double-click it). It's a single self-contained file, so no server is needed.

**3. Reuse the data.** The CSV files open in Excel or Google Sheets and load with one line of pandas. Every row has a `source_url`, so you can check any number against the original release. For the same data across all projects, see [India Payments Data](https://github.com/abhinav-tarkar/india-payments-data).

> **The CSV files here are copies.** They come from [india-payments-data](https://github.com/abhinav-tarkar/india-payments-data), the one place to change a number. A check fails if a copy is edited by hand, and every Monday a pull request brings in new rows.

## Data dates and checks

Data as of **31 October 2026**. Each row has an `as_of` date: the last day of the period it describes, not the day it was published.

```bash
python3 validate.py
```

This checks the columns, number ranges, dates, source links and totals, and that the page shows the same figures. It runs on every push.

## Files

| File | Contents |
| --- | --- |
| `data.csv` | Monthly cards outstanding and spend, Jan–Oct 2026, with source links |
| `issuers.csv` | HDFC Bank, SBI Card, ICICI Bank and Axis Bank: spend and cards, Jan, Apr and Oct 2026 |
| `issuers_apr2026.csv` | HDFC Bank, SBI Card and ICICI Bank, April 2026, with year-on-year growth |
| `validate.py` | Data checks |
| `analysis.py` | Spend per card, index and issuer comparison |
| `index.html` | The dashboard (open in a browser) |

## Contributing

Corrections are welcome, especially with a link to the official release. See [CONTRIBUTING.md](CONTRIBUTING.md).

---

Part of [Abhinav Kumar Tarkar's product portfolio](https://abhinav-tarkar.github.io/). Figures are compiled from public RBI and NPCI releases as reported in the press; every row links to its source. Product proposals are my own and do not reflect any employer's plans.
