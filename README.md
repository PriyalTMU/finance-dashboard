# 💰 Finance Dashboard

A personal finance dashboard built with **Python**, **Streamlit**, **pandas** and **Plotly**. Upload a bank statement CSV, sort transactions into categories, and see where your money goes, all in your browser.

🚀 **Live demo:** https://priyal-finance-dashboard.streamlit.app

## Features

- 📂 **Upload a CSV** bank statement
- 🏷️ **Auto-categorize** transactions using saved merchant keywords
- ✏️ **Edit categories** in an interactive table and create new ones
- 🧠 **Learns as you go**: once you categorize a merchant, it is categorized automatically next time
- 📊 **Expense summary** with totals per category and an interactive pie chart
- 💵 **Payments tab** showing total income and deposits

## Tech Stack

| Tool | Purpose |
|------|---------|
| [Streamlit](https://streamlit.io) | Web interface |
| [pandas](https://pandas.pydata.org) | Reading and processing CSV data |
| [Plotly](https://plotly.com/python/) | Interactive charts |

## Getting Started

### Prerequisites
- Python 3.10 or newer
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/PriyalTMU/finance-dashboard.git
   cd finance-dashboard
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   .venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run main.py
   ```
   The app opens in your browser at `http://localhost:8501`.

![App screenshot](screenshot.png)


## Usage

1. Click **Upload** and select a CSV file. Try `sample_bank_statement.csv` to start.
2. Add categories (e.g. *Groceries*, *Transport*, *Subscriptions*) with **Add Category**.
3. Assign categories to transactions in the table, then click **Apply Changes**.
4. Your choices are saved to `categories.json`, so matching transactions are categorized automatically in future uploads.

## CSV Format

The app expects a CSV with these columns:

| Column | Example |
|--------|---------|
| `Date` | `28 Feb 2025` |
| `Details` | `LOBLAWS` |
| `Amount` | `127.60` or `"2,171.39"` |
| `Currency` | `CAD` |
| `Debit/Credit` | `Debit` or `Credit` |
| `Status` | `SETTLED` |

The included `sample_bank_statement.csv` contains **fictional data** for testing.

## Project Structure

```
finance-dashboard/
├── main.py                     # The Streamlit app
├── categories.json             # Saved categories and merchant keywords
├── sample_bank_statement.csv   # Fictional sample data
├── requirements.txt            # Python dependencies
└── README.md
```

## Privacy

Everything runs locally on your computer. Your data is not uploaded anywhere. Real bank statements are excluded from this repository by `.gitignore`. Never commit your real financial data.

## Future Improvements

- [ ] Partial keyword matching (e.g. `UBER` matches `UBER *TRIP 123`)
- [ ] Filter transactions by month
- [ ] Monthly spending bar chart
- [ ] Support for more bank CSV formats

