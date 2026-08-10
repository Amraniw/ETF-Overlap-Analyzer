# ETF Overlap Analyzer

A Python command-line application that compares two exchange-traded funds using real ETF data.
The program calculates the weighted overlap between two ETFs, identifies their largest shared holdings, compares their sector allocations, and generates simple written insights about the results.
This project was built as a standalone Python application before being expanded into a separate professional web application.


## Features 

- Fetches real ETF holdings from the Alpha Vantage API
- Accepts two ETF ticker symbols from the user
- Finds all holdings shared by both ETFs
- Calculates a weighted overlap score
- Displays the top 10 holdings contributing to the overlap
- Compares sector allocations
- Sorts sectors by their largest allocation differences
- Generates written ETF comparison insights
- Handles invalid ETF symbols without crashing
- Keeps the API key secure using environment variables

## How It Works

For every stock that appears in both ETFs, the program takes the smaller of the two portfolio weights.

Example:

```text
AAPL in ETF 1: 6.5%
AAPL in ETF 2: 8.0%

Shared weight: 6.5%
```

The shared weights are added together to calculate the final weighted overlap score.

A higher score means a larger portion of the two ETFs is invested in the same companies.

## Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd etf_overlap_analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate it

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add your Alpha Vantage API key

Create a `.env` file in the project folder:

```env
ALPHA_VANTAGE_API_KEY=your_api_key_here
```

Each user should use their own Alpha Vantage API key.

## Run

```bash
python main.py
```

Then enter two ETF tickers:

```text
Enter the first ETF ticker: VOO
Enter the second ETF ticker: QQQ
```

## Project Structure

```text
etf_overlap_analyzer/
├── main.py
├── etf_api.py
├── analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

- `main.py` — runs the command-line application
- `etf_api.py` — fetches ETF data from Alpha Vantage
- `analysis.py` — contains the overlap, sector, and insight logic

## Web App Extension

This CLI project will also serve as the foundation for a separate full-stack web application.

## Disclaimer

This project is for educational and informational purposes only and is not financial advice.