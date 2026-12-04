# Stock Portfolio Tracker

A beginner-friendly, command-line stock portfolio tracker built with
Python as part of the **CodeAlpha Python Programming Internship**.

The program lets users enter stock symbols and the number of shares they
own, calculates the value of each holding using predefined sample
prices, displays the total portfolio value, and saves the report to a
text file.

## Features

-   Stores sample stock prices in a Python dictionary.
-   Accepts multiple stock holdings in one session.
-   Accepts stock symbols in uppercase or lowercase.
-   Checks whether a stock symbol is supported.
-   Validates share quantities and rejects invalid, zero, or negative
    values.
-   Calculates the value of each holding and the total investment.
-   Displays a portfolio report in the terminal.
-   Saves the report to `portfolio.txt`.

## Supported Stocks

The project currently uses these manually defined sample prices:

  Stock symbol     Sample price per share
  -------------- ------------------------
  AAPL                              \$180
  TSLA                              \$250
  MSFT                              \$400

**Note:** These prices are hardcoded examples. The program does not
retrieve live market prices and should not be used as a real-time
trading or investment tool.

## Requirements

-   Python 3 installed on your computer.
-   No third-party Python packages are required.

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/StarboyObed/CodeAlpha_StockPortfolioTracker.git
```

### 2. Open the project folder

``` bash
cd CodeAlpha_StockPortfolioTracker
```

### 3. Run the program

On Windows:

``` powershell
py stock_tracker.py
```

Alternatively:

``` bash
python stock_tracker.py
```

## How to Use

1.  Run the program.
2.  Enter a supported stock symbol when prompted.
3.  Enter the number of shares.
4.  Repeat for other stocks.
5.  Enter `DONE` when you have finished entering holdings.
6.  Review the portfolio summary in the terminal.
7.  Open `portfolio.txt` in the project folder to view the saved report.

Example session:

``` text
Enter stock symbol (or DONE to finish): AAPL
Enter quantity of shares: 10

Enter stock symbol (or DONE to finish): TSLA
Enter quantity of shares: 5

Enter stock symbol (or DONE to finish): DONE

STOCK PORTFOLIO REPORT
----------------------
AAPL - 10 shares - $1800
TSLA - 5 shares - $1250
----------------------
Total Investment: $3050

Portfolio successfully saved to portfolio.txt!
```

The exact report depends on the stocks and quantities entered.

## Project Structure

``` text
CodeAlpha_StockPortfolioTracker/
├── stock_tracker.py
├── portfolio.txt
└── README.md
```

`portfolio.txt` is generated or updated when a non-empty portfolio is
processed.

## Concepts Practised

-   Variables and user input
-   Dictionaries
-   Lists and the `append()` method
-   `while` and `for` loops
-   Conditional statements
-   Basic arithmetic
-   Exception handling with `try` and `except`
-   File handling with `open()`

## Author

**Obed Kapepa**\
GitHub: [@StarboyObed](https://github.com/StarboyObed)

## Internship

Developed as a project for the **CodeAlpha Python Programming
Internship**.
