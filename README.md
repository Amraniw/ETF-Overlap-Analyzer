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
